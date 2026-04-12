# weather_service.py
# Weather Service for Smart Farming Dashboard
#
# Wraps OpenWeatherMap API to provide real-time weather data and
# farming-specific advisories (irrigation, spraying, harvesting, planting).

import logging
import requests
import streamlit as st
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

# Import config (falls back to defaults if config not present)
try:
    from config import OPENWEATHER_API_KEY, DEFAULT_CITY, DEFAULT_LATITUDE, DEFAULT_LONGITUDE
except ImportError:
    OPENWEATHER_API_KEY = None
    DEFAULT_CITY        = "Udaipur"
    DEFAULT_LATITUDE    = 24.5854
    DEFAULT_LONGITUDE   = 73.7125


class WeatherService:
    """
    Fetches real-time weather data and 7-day forecasts from OpenWeatherMap API.

    Usage:
        svc = WeatherService()
        if svc.is_configured():
            weather = svc.get_current_weather(lat=24.58, lon=73.71)
    """

    BASE_URL = "https://api.openweathermap.org/data/2.5"

    def __init__(self, api_key: str = None):
        """
        Initializes the WeatherService.

        Args:
            api_key: OpenWeatherMap API key.
                     If not provided, reads from config.
        """
        self.api_key  = api_key or OPENWEATHER_API_KEY
        self.base_url = self.BASE_URL

    def is_configured(self) -> bool:
        """
        Returns True if a valid API key is configured
        (non-empty, not placeholder, min 32 chars).
        """
        return (
            bool(self.api_key)
            and self.api_key != "YOUR_API_KEY_HERE"
            and len(self.api_key) >= 32
        )

    def get_current_weather(self, lat, lon):
        """Get current weather for given coordinates (cached 5 min)."""
        if not self.is_configured():
            return None
        return _fetch_current_weather(self.api_key, lat, lon)

    def get_forecast(self, lat, lon):
        """Get 7-day weather forecast including today (cached 5 min)."""
        if not self.is_configured():
            return None
        return _fetch_forecast(self.api_key, lat, lon)

    def get_weather_emoji(self, condition):
        """Convert weather condition string to an emoji."""
        condition = condition.lower()
        emoji_map = {
            "clear"           : "☀️",
            "sunny"           : "☀️",
            "few clouds"      : "⛅",
            "scattered clouds": "🌤️",
            "broken clouds"   : "☁️",
            "overcast"        : "☁️",
            "clouds"          : "☁️",
            "light rain"      : "🌦️",
            "drizzle"         : "🌦️",
            "shower"          : "🌧️",
            "rain"            : "🌧️",
            "thunderstorm"    : "⛈️",
            "snow"            : "❄️",
            "mist"            : "🌫️",
            "fog"             : "🌫️",
            "haze"            : "🌫️",
            "smoke"           : "🌫️",
            "dust"            : "🌪️",
            "tornado"         : "🌪️",
        }
        for key, emoji in emoji_map.items():
            if key in condition:
                return emoji
        return "🌤️"


# =============================================================================
# CACHED API FETCH FUNCTIONS
# Defined at module level so @st.cache_data works correctly on hashable args.
# =============================================================================

@st.cache_data(ttl=300)
def _fetch_current_weather(api_key: str, lat: float, lon: float):
    """Cached fetch of current weather. TTL = 5 minutes."""
    base_url = "https://api.openweathermap.org/data/2.5"
    try:
        response = requests.get(
            f"{base_url}/weather",
            params={
                "lat"  : lat,
                "lon"  : lon,
                "appid": api_key,
                "units": "metric",
            },
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()

        return {
            "temperature"   : round(data["main"]["temp"], 1),
            "feels_like"    : round(data["main"]["feels_like"], 1),
            "temp_min"      : round(data["main"]["temp_min"], 1),
            "temp_max"      : round(data["main"]["temp_max"], 1),
            "humidity"      : data["main"]["humidity"],
            "pressure"      : data["main"]["pressure"],
            "wind_speed"    : round(data["wind"]["speed"] * 3.6, 1),
            "wind_direction": data["wind"].get("deg", 0),
            "description"   : data["weather"][0]["description"].title(),
            "icon"          : data["weather"][0]["icon"],
            "main"          : data["weather"][0]["main"],
            "clouds"        : data["clouds"]["all"],
            "visibility"    : data.get("visibility", 10000) / 1000,
            "city_name"     : data["name"],
            "country"       : data["sys"]["country"],
            "sunrise"       : datetime.fromtimestamp(
                                data["sys"]["sunrise"]
                              ).strftime("%H:%M"),
            "sunset"        : datetime.fromtimestamp(
                                data["sys"]["sunset"]
                              ).strftime("%H:%M"),
        }

    except requests.exceptions.RequestException as e:
        logger.error(f"Weather API Error: {e}")
        return None
    except KeyError as e:
        logger.error(f"Weather data parsing error: {e}")
        return None


@st.cache_data(ttl=300)
def _fetch_forecast(api_key: str, lat: float, lon: float):
    """
    Cached fetch of forecast — exactly 7 days including today.
    TTL = 5 minutes.

    OpenWeatherMap free tier only provides 5 days of 3-hour interval data.
    Strategy:
        Day 1  → current weather API  (always complete)
        Days 2-6 → grouped from forecast API slots
        Day 7  → extrapolated from Day 6 if API doesn't reach 7 days
    """
    base_url  = "https://api.openweathermap.org/data/2.5"
    today_str = datetime.now().strftime("%Y-%m-%d")

    try:
        # ── Step 1: current weather → today (Day 1) ───────────────────────────
        current_resp = requests.get(
            f"{base_url}/weather",
            params={
                "lat"  : lat,
                "lon"  : lon,
                "appid": api_key,
                "units": "metric",
            },
            timeout=10,
        )
        current_resp.raise_for_status()
        current = current_resp.json()

        # ── Step 2: 5-day / 3-hour forecast ──────────────────────────────────
        forecast_resp = requests.get(
            f"{base_url}/forecast",
            params={
                "lat"  : lat,
                "lon"  : lon,
                "appid": api_key,
                "units": "metric",
            },
            timeout=10,
        )
        forecast_resp.raise_for_status()
        data = forecast_resp.json()

        # ── Step 3: group 3-hour slots by date ───────────────────────────────
        daily_forecasts = {}
        for item in data["list"]:
            date = datetime.fromtimestamp(item["dt"]).strftime("%Y-%m-%d")

            if date not in daily_forecasts:
                daily_forecasts[date] = {
                    "temps"      : [],
                    "humidity"   : [],
                    "description": item["weather"][0]["description"],
                    "icon"       : item["weather"][0]["icon"],
                    "main"       : item["weather"][0]["main"],
                    "rain_chance": item.get("pop", 0) * 100,
                }

            daily_forecasts[date]["temps"].append(item["main"]["temp"])
            daily_forecasts[date]["humidity"].append(item["main"]["humidity"])
            daily_forecasts[date]["rain_chance"] = max(
                daily_forecasts[date]["rain_chance"],
                item.get("pop", 0) * 100,
            )

        # ── Step 4: build today entry ─────────────────────────────────────────
        if today_str in daily_forecasts:
            today_temps    = daily_forecasts[today_str]["temps"]
            today_humidity = daily_forecasts[today_str]["humidity"]
            today_desc     = daily_forecasts[today_str]["description"]
            today_icon     = daily_forecasts[today_str]["icon"]
            today_main     = daily_forecasts[today_str]["main"]
            today_rain     = daily_forecasts[today_str]["rain_chance"]

            # Merge current temp for accurate daily range
            today_temps.append(current["main"]["temp"])
            today_temp_max = round(max(today_temps), 1)
            today_temp_min = round(min(today_temps), 1)
            today_temp_avg = round(sum(today_temps) / len(today_temps), 1)
            today_hum      = round(sum(today_humidity) / len(today_humidity))
        else:
            # Fallback — no forecast slots left for today (late in the day)
            today_temp_max = round(current["main"]["temp_max"], 1)
            today_temp_min = round(current["main"]["temp_min"], 1)
            today_temp_avg = round(current["main"]["temp"], 1)
            today_hum      = current["main"]["humidity"]
            today_desc     = current["weather"][0]["description"]
            today_icon     = current["weather"][0]["icon"]
            today_main     = current["weather"][0]["main"]
            today_rain     = 0

        today_entry = {
            "date"          : today_str,
            "day_name"      : datetime.now().strftime("%a"),
            "full_day"      : datetime.now().strftime("%A"),
            "date_formatted": datetime.now().strftime("%d %b"),
            "temp_max"      : today_temp_max,
            "temp_min"      : today_temp_min,
            "temp_avg"      : today_temp_avg,
            "humidity"      : today_hum,
            "description"   : today_desc.title(),
            "icon"          : today_icon,
            "main"          : today_main,
            "rain_chance"   : round(today_rain),
        }

        # ── Step 5: today first then next forecast days ───────────────────────
        result = [today_entry]

        for date, values in daily_forecasts.items():
            # Skip today — already added above as Day 1
            if date == today_str:
                continue

            result.append({
                "date"          : date,
                "day_name"      : datetime.strptime(date, "%Y-%m-%d").strftime("%a"),
                "full_day"      : datetime.strptime(date, "%Y-%m-%d").strftime("%A"),
                "date_formatted": datetime.strptime(date, "%Y-%m-%d").strftime("%d %b"),
                "temp_max"      : round(max(values["temps"]), 1),
                "temp_min"      : round(min(values["temps"]), 1),
                "temp_avg"      : round(sum(values["temps"]) / len(values["temps"]), 1),
                "humidity"      : round(sum(values["humidity"]) / len(values["humidity"])),
                "description"   : values["description"].title(),
                "icon"          : values["icon"],
                "main"          : values["main"],
                "rain_chance"   : round(values["rain_chance"]),
            })

        # ── Step 6: pad to exactly 7 days if API returned fewer ──────────────
        # OpenWeatherMap free tier max = 5 days so we may only have 6
        # Extrapolate the missing day(s) from the last available day
        while len(result) < 7:
            last      = result[-1]
            last_date = datetime.strptime(last["date"], "%Y-%m-%d")
            next_date = last_date + timedelta(days=1)
            next_str  = next_date.strftime("%Y-%m-%d")

            result.append({
                "date"          : next_str,
                "day_name"      : next_date.strftime("%a"),
                "full_day"      : next_date.strftime("%A"),
                "date_formatted": next_date.strftime("%d %b"),
                "temp_max"      : round(last["temp_max"] + 0.5, 1),
                "temp_min"      : round(last["temp_min"] - 0.5, 1),
                "temp_avg"      : round(last["temp_avg"], 1),
                "humidity"      : last["humidity"],
                "description"   : last["description"],
                "icon"          : last["icon"],
                "main"          : last["main"],
                "rain_chance"   : last["rain_chance"],
            })

        # Always return exactly 7 days including today
        return result[:7]

    except requests.exceptions.RequestException as e:
        logger.error(f"Forecast API Error: {e}")
        return None
    except (KeyError, ValueError) as e:
        logger.error(f"Forecast data parsing error: {e}")
        return None


@st.cache_resource
def get_weather_service():
    """Creates and returns a single cached WeatherService instance."""
    return WeatherService()


# =============================================================================
# FARMING ADVISOR
# =============================================================================

class FarmingAdvisor:
    """Provides farming-specific weather recommendations."""

    @staticmethod
    def get_recommendations(weather_data):
        """Analyze weather and provide farming recommendations."""
        if not weather_data:
            return None

        temp        = weather_data["temperature"]
        humidity    = weather_data["humidity"]
        wind_speed  = weather_data["wind_speed"]
        description = weather_data["description"].lower()

        recommendations = {
            "irrigation": {"status": "", "color": "", "advice": ""},
            "spraying"  : {"status": "", "color": "", "advice": ""},
            "harvesting": {"status": "", "color": "", "advice": ""},
            "planting"  : {"status": "", "color": "", "advice": ""},
            "alerts"    : [],
        }

        # ── Irrigation ────────────────────────────────────────────────────────
        if humidity < 40:
            recommendations["irrigation"] = {
                "status": "High Priority",
                "color" : "red",
                "advice": "Low humidity - Increase irrigation",
            }
            recommendations["alerts"].append(
                "💧 Crops need extra water due to low humidity"
            )
        elif humidity < 60:
            recommendations["irrigation"] = {
                "status": "Normal",
                "color" : "amber",
                "advice": "Maintain regular irrigation schedule",
            }
        else:
            recommendations["irrigation"] = {
                "status": "Low Priority",
                "color" : "green",
                "advice": "High humidity - Reduce watering",
            }

        # ── Spraying ──────────────────────────────────────────────────────────
        if wind_speed > 15:
            recommendations["spraying"] = {
                "status": "Not Recommended",
                "color" : "red",
                "advice": "Wind too strong for spraying",
            }
            recommendations["alerts"].append(
                "💨 Avoid spraying - high wind speed"
            )
        elif "rain" in description:
            recommendations["spraying"] = {
                "status": "Not Recommended",
                "color" : "red",
                "advice": "Rain expected - postpone spraying",
            }
        elif wind_speed < 8:
            recommendations["spraying"] = {
                "status": "Ideal",
                "color" : "green",
                "advice": "Perfect conditions for spraying",
            }
        else:
            recommendations["spraying"] = {
                "status": "Acceptable",
                "color" : "amber",
                "advice": "Monitor wind conditions",
            }

        # ── Harvesting ────────────────────────────────────────────────────────
        if "rain" in description or "storm" in description:
            recommendations["harvesting"] = {
                "status": "Not Recommended",
                "color" : "red",
                "advice": "Wet conditions - delay harvest",
            }
            recommendations["alerts"].append(
                "🌧️ Postpone harvesting due to rain"
            )
        elif humidity > 85:
            recommendations["harvesting"] = {
                "status": "Caution",
                "color" : "amber",
                "advice": "High humidity may affect quality",
            }
        else:
            recommendations["harvesting"] = {
                "status": "Good",
                "color" : "green",
                "advice": "Favorable conditions for harvest",
            }

        # ── Planting ──────────────────────────────────────────────────────────
        if temp < 10:
            recommendations["planting"] = {
                "status": "Too Cold",
                "color" : "red",
                "advice": "Temperature too low for planting",
            }
            recommendations["alerts"].append(
                "❄️ Frost risk - protect seedlings"
            )
        elif temp > 40:
            recommendations["planting"] = {
                "status": "Too Hot",
                "color" : "red",
                "advice": "Extreme heat - avoid planting",
            }
            recommendations["alerts"].append(
                "🔥 Heat stress risk for crops"
            )
        elif 18 <= temp <= 32 and 50 <= humidity <= 80:
            recommendations["planting"] = {
                "status": "Ideal",
                "color" : "green",
                "advice": "Perfect conditions for planting",
            }
        else:
            recommendations["planting"] = {
                "status": "Acceptable",
                "color" : "amber",
                "advice": "Conditions are moderate",
            }

        return recommendations


# =============================================================================
# CITY COORDINATES
# =============================================================================

INDIAN_CITIES = {
    "Udaipur"           : (24.5854, 73.7125),
    "New Delhi"         : (28.6139, 77.2090),
    "Mumbai"            : (19.0760, 72.8777),
    "Bangalore"         : (12.9716, 77.5946),
    "Chennai"           : (13.0827, 80.2707),
    "Kolkata"           : (22.5726, 88.3639),
    "Hyderabad"         : (17.3850, 78.4867),
    "Pune"              : (18.5204, 73.8567),
    "Ahmedabad"         : (23.0225, 72.5714),
    "Jaipur"            : (26.9124, 75.7873),
    "Lucknow"           : (26.8467, 80.9462),
    "Chandigarh"        : (30.7333, 76.7794),
    "Bhopal"            : (23.2599, 77.4126),
    "Patna"             : (25.5941, 85.1376),
    "Nagpur"            : (21.1458, 79.0882),
    "Indore"            : (22.7196, 75.8577),
    "Coimbatore"        : (11.0168, 76.9558),
    "Visakhapatnam"     : (17.6868, 83.2185),
    "Ludhiana"          : (30.9010, 75.8573),
    "Agra"              : (27.1767, 78.0081),
    "Varanasi"          : (25.3176, 82.9739),
    "Amritsar"          : (31.6340, 74.8723),
    "Srinagar"          : (34.0837, 74.7973),
    "Dehradun"          : (30.3165, 78.0322),
    "Ranchi"            : (23.3441, 85.3096),
    "Bhubaneswar"       : (20.2961, 85.8245),
    "Thiruvananthapuram": (8.5241,  76.9366),
    "Guwahati"          : (26.1445, 91.7362),
    "Raipur"            : (21.2514, 81.6296),
    "Jodhpur"           : (26.2389, 73.0243),
    "Kota"              : (25.2138, 75.8648),
    "Ajmer"             : (26.4499, 74.6399),
}


def get_city_coordinates(city_name):
    """Get coordinates for a city. Falls back to default if not found."""
    return INDIAN_CITIES.get(
        city_name,
        (DEFAULT_LATITUDE, DEFAULT_LONGITUDE),
    )


def get_default_location():
    """Get default farm location from config."""
    return DEFAULT_CITY, DEFAULT_LATITUDE, DEFAULT_LONGITUDE