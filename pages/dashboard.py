# pages/dashboard.py
# Dashboard Page - Main landing page with weather and farm overview

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    section_title,
    render_realtime_clock,
    weather_main_card,
    weather_metrics_row,
    weather_forecast_card,
    weather_alerts_card,
    farming_recommendations_card,
    weather_not_configured_card,
    field_health_map,
    top_harvests_card,
    yield_analysis_chart,
    seed_stock_levels_card,
    revenue_split_donut,
)

from weather_service import (
    WeatherService,
    FarmingAdvisor,
    get_city_coordinates,
)

try:
    from config import DEFAULT_CITY
except ImportError:
    DEFAULT_CITY = "Udaipur"


@st.cache_resource
def get_weather_service():
    """Creates and returns a cached WeatherService instance."""
    return WeatherService()


def page_dashboard():
    """
    Dashboard page with weather and farm overview.
    Main landing page displaying real-time weather, KPIs, charts, and farm status.
    """
    weather_service = get_weather_service()

    # Initialize farm city in session state
    if "farm_city" not in st.session_state:
        st.session_state["farm_city"] = DEFAULT_CITY

    city_name = st.session_state["farm_city"]
    lat, lon  = get_city_coordinates(city_name)

    # Initialize weather data
    weather_data     = None
    forecast_data    = None
    recommendations  = None

    # Fetch weather data if API is configured
    if weather_service.is_configured():
        weather_data  = weather_service.get_current_weather(lat, lon)
        forecast_data = weather_service.get_forecast(lat, lon)

    # -------------------------------------------------------------------------
    # HEADER
    # -------------------------------------------------------------------------
    header_col1, header_col2 = st.columns(
        [2.5, 1.5],
        gap="small",
        vertical_alignment="center",
    )
    with header_col1:
        page_title("Dashboard", "Welcome back, James Mason", show_live=True)
    with header_col2:
        render_realtime_clock()

    spacer(10)

    # -------------------------------------------------------------------------
    # WEATHER SECTION
    # -------------------------------------------------------------------------
    if weather_data:
        weather_emoji   = weather_service.get_weather_emoji(weather_data["description"])
        advisor         = FarmingAdvisor()
        recommendations = advisor.get_recommendations(weather_data)

        # Main weather card
        weather_main_card(weather_data, weather_emoji)

        # Weather metrics row
        weather_metrics_row(weather_data)

        spacer(20)

        # Forecast and recommendations columns
        forecast_col, recommend_col = st.columns([1.5, 1], gap="medium")

        with forecast_col:
            weather_forecast_card(forecast_data, weather_service)
            if recommendations and recommendations["alerts"]:
                weather_alerts_card(recommendations["alerts"])

        with recommend_col:
            farming_recommendations_card(recommendations)

        spacer(20)

    else:
        weather_not_configured_card()

        # -------------------------------------------------------------------------
    # FARM OVERVIEW KPIs
    # -------------------------------------------------------------------------
    section_title("Farm Overview", "&#128200;")

    # Pre-build weather card content based on API availability
    if weather_data:
        weather_emoji       = weather_service.get_weather_emoji(weather_data["description"])
        weather_value       = f"{weather_data['temperature']}&#176;C"
        weather_badge       = f"{weather_emoji} {weather_data['description']}"
        weather_badge_class = "b-blue"
        weather_footer      = f"Humidity: {weather_data['humidity']}%"
    else:
        weather_value       = "N/A"
        weather_badge       = "Configure API in config.py"
        weather_badge_class = "b-gray"
        weather_footer      = ""

    # All four KPI cards in one single HTML block
    # display:flex guarantees identical size, same row, proportionate width
    st.markdown(
        f'<div style="display:flex;flex-direction:row;gap:16px;'
        f'margin-bottom:20px;align-items:stretch;">'

        # Card 1 — Current Weather
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Current Weather</div>'
        f'<div class="kpi">{weather_value}</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge {weather_badge_class}">{weather_badge}</span>'
        f'</div>'
        f'<div class="sub">{weather_footer}</div>'
        f'</div>'

        # Card 2 — Field Health
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Field Health</div>'
        f'<div class="kpi">92% Optimal</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-green">3 Fields need attention</span>'
        f'</div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 3 — Active Alerts
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Active Alerts</div>'
        f'<div class="kpi">4 Critical</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-red">Pest detected in Field A</span>'
        f'</div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 4 — Est. Revenue
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Est. Revenue</div>'
        f'<div class="kpi">$12.5k</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-amber">&#9650; 8% vs last month</span>'
        f'</div>'
        f'<div class="sub"></div>'
        f'</div>'

        f'</div>',
        unsafe_allow_html=True,
    )

    spacer(10)

    # -------------------------------------------------------------------------
    # FIELD HEALTH MAP & TOP HARVESTS
    # -------------------------------------------------------------------------
    c1, c2 = st.columns([2, 1], gap="medium")

    with c1:
        field_health_map()

    with c2:
        top_harvests_card()

    spacer(24)

    # -------------------------------------------------------------------------
    # YIELD ANALYSIS, STOCK LEVELS & REVENUE
    # -------------------------------------------------------------------------
    a1, a2, a3 = st.columns([1.5, 1.2, 1], gap="medium")

    with a1:
        yield_analysis_chart()

    with a2:
        seed_stock_levels_card()

    with a3:
        revenue_split_donut()