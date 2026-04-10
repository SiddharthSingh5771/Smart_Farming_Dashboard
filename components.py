# components.py
# Reusable UI Components for Smart Farming Dashboard
# ALL components rendered via CSS/HTML — no native Streamlit widgets for layout

import streamlit as st
import streamlit.components.v1 as components
import plotly.graph_objects as go
import numpy as np
from datetime import datetime

# Color palette for consistent theming
COLOR_SCHEME = {
    "bg0": "#0b1020",
    "bg1": "#0f172a",
    "card": "rgba(255,255,255,0.06)",
    "border": "rgba(255,255,255,0.10)",
    "text": "#e5e7eb",
    "muted": "#cbd5e1",
    "title": "#f9fafb",
    "grid": "rgba(255,255,255,0.10)",
    "green": "#22c55e",
    "amber": "#f59e0b",
    "red": "#ef4444",
    "blue": "#3b82f6",
    "chip": "rgba(148,163,184,0.15)"
}


# =============================================================================
# PAGE TITLE  (pure CSS gradient heading)
# =============================================================================

def page_title(title, subtitle="", show_live=False):
    """Render a page title with gradient text and optional LIVE indicator."""
    live_html = ""
    if show_live:
        live_html = """
            <span class="live-indicator" style="margin-left:16px; vertical-align:middle;">
                <span class="live-dot"></span> LIVE
            </span>
        """

    subtitle_html = ""
    if subtitle:
        subtitle_html = f'<div style="font-size:0.85rem; color:{COLOR_SCHEME["muted"]}; margin-top:4px;">{subtitle}</div>'

    st.markdown(f"""
        <div style="margin-bottom:4px;">
            <h1 style="margin:0; font-size:2rem; background:linear-gradient(to right,#4ade80,#22c55e);
                       -webkit-background-clip:text; -webkit-text-fill-color:transparent; line-height:1.2;
                       display:inline-block;">
                {title}
            </h1>
            {live_html}
            {subtitle_html}
        </div>
    """, unsafe_allow_html=True)


def section_title(title, icon=""):
    """Render a section title via CSS."""
    display_text = f"{icon} {title}" if icon else title
    st.markdown(f'<div class="section-title">{display_text}</div>', unsafe_allow_html=True)


def spacer(height=20):
    """Add vertical spacing via CSS."""
    st.markdown(f'<div style="height:{height}px;"></div>', unsafe_allow_html=True)


# =============================================================================
# CARD WRAPPERS
# =============================================================================

def card_start(title, icon=""):
    """Render the start of a custom card div."""
    st.markdown(f'''
        <div class="card">
            <div class="card-header">{icon} {title}</div>
    ''', unsafe_allow_html=True)


def card_end():
    """Render the end of a custom card div."""
    st.markdown('</div>', unsafe_allow_html=True)


# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def apply_dark_plotly(fig, height=320):
    """Apply dark theme styling to Plotly figures."""
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=COLOR_SCHEME["text"], size=13),
        legend=dict(font=dict(color=COLOR_SCHEME["text"])),
    )
    fig.update_xaxes(showgrid=False, color=COLOR_SCHEME["text"])
    fig.update_yaxes(
        showgrid=True,
        gridcolor=COLOR_SCHEME["grid"],
        zeroline=False,
        color=COLOR_SCHEME["text"]
    )
    return fig


# =============================================================================
# CLOCK COMPONENT  (iframe — must stay as components.html)
# =============================================================================

def render_realtime_clock():
    """Displays a real-time updating clock."""
    clock_html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: 'Inter', sans-serif;
                background: transparent;
                display: flex;
                justify-content: flex-end;
                align-items: center;
                height: 100%;
            }
            .clock-container {
                text-align: right;
                padding: 12px 24px;
                background: rgba(30, 41, 59, 0.4);
                border-radius: 16px;
                border: 1px solid rgba(255,255,255,0.08);
                backdrop-filter: blur(10px);
                min-width: 250px;
            }
            .date { font-size: 16px; font-weight: 500; color: #e2e8f0; margin-bottom: 4px; white-space: nowrap; }
            .time { font-size: 28px; font-weight: 800; color: #22c55e; letter-spacing: 0.5px; margin: 4px 0; font-variant-numeric: tabular-nums; white-space: nowrap; }
            .day { font-size: 13px; font-weight: 500; color: #94a3b8; margin-top: 4px; white-space: nowrap; }
        </style>
    </head>
    <body>
        <div class="clock-container">
            <div class="date" id="date">Loading...</div>
            <div class="time" id="time">🕐 --:--:-- --</div>
            <div class="day" id="day">Loading...</div>
        </div>
        <script>
            function updateClock() {
                const now = new Date();
                let hours = now.getHours();
                const ampm = hours >= 12 ? 'PM' : 'AM';
                hours = hours % 12 || 12;
                const minutes = String(now.getMinutes()).padStart(2, '0');
                const seconds = String(now.getSeconds()).padStart(2, '0');
                document.getElementById('time').textContent = '🕐 ' + String(hours).padStart(2, '0') + ':' + minutes + ':' + seconds + ' ' + ampm;
                document.getElementById('date').textContent = '📅 ' + now.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });
                document.getElementById('day').textContent = now.toLocaleDateString('en-US', { weekday: 'long' });
            }
            updateClock();
            setInterval(updateClock, 1000);
        </script>
    </body>
    </html>
    '''
    components.html(clock_html, height=105)


# =============================================================================
# KPI CARD  (pure CSS)
# =============================================================================

def kpi_card(title, value, badge_text="", badge_kind="gray", footer=""):
    """Render a KPI card using pure CSS."""
    badge_html = ""
    if badge_text:
        badge_html = f'<span class="badge b-{badge_kind}">{badge_text}</span>'

    footer_html = ""
    if footer:
        footer_html = f'<div class="kpi-footer">{footer}</div>'

    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">{title}</div>
            <div class="kpi-value">{value}</div>
            {badge_html}
            {footer_html}
        </div>
    """, unsafe_allow_html=True)


def metric_card(icon, value, label):
    """Render a small metric card using pure CSS."""
    st.markdown(f"""
        <div class="card" style="padding:14px 10px;">
            <div class="metric-container">
                <div class="metric-icon">{icon}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-label">{label}</div>
            </div>
        </div>
    """, unsafe_allow_html=True)


# =============================================================================
# WEATHER COMPONENTS  (pure CSS)
# =============================================================================

def weather_main_card(weather_data, weather_emoji):
    """Render the main weather display card using pure CSS."""
    st.markdown(f"""
        <div class="weather-main-card">
            <div class="weather-left">
                <div class="weather-city">
                    📍 {weather_data['city_name']}, {weather_data['country']}
                    <span class="live-indicator" style="margin-left:8px;">
                        <span class="live-dot"></span> Real-time
                    </span>
                </div>
                <div class="weather-row">
                    <div class="weather-emoji-large">{weather_emoji}</div>
                    <div>
                        <div class="weather-temp-large">{weather_data['temperature']}°C</div>
                        <div class="weather-feels">Feels like {weather_data['feels_like']}°C</div>
                        <div class="weather-desc">{weather_data['description']}</div>
                    </div>
                </div>
            </div>
            <div class="weather-right">
                <div class="weather-hilo-label">High / Low</div>
                <div class="weather-hilo-value">{weather_data['temp_max']}° / {weather_data['temp_min']}°</div>
            </div>
        </div>
    """, unsafe_allow_html=True)


def weather_metrics_row(weather_data):
    """Render a row of weather metric cards using pure CSS."""
    metrics = [
        ("💧", f"{weather_data['humidity']}%", "Humidity"),
        ("💨", f"{weather_data['wind_speed']} km/h", "Wind"),
        ("👁️", f"{weather_data['visibility']} km", "Visibility"),
        ("🌡️", f"{weather_data['pressure']} hPa", "Pressure"),
        ("🌅", weather_data['sunrise'], "Sunrise"),
        ("🌇", weather_data['sunset'], "Sunset"),
    ]

    cards_html = ""
    for icon, value, label in metrics:
        cards_html += f"""
            <div class="weather-metric-card">
                <div style="font-size:1.3rem; margin-bottom:4px;">{icon}</div>
                <div class="metric-value" style="font-size:0.95rem;">{value}</div>
                <div class="metric-label" style="font-size:0.72rem;">{label}</div>
            </div>
        """

    st.markdown(f'<div class="grid-6">{cards_html}</div>', unsafe_allow_html=True)


def weather_forecast_card(forecast_data, weather_service):
    """Render the 7-day weather forecast card using pure CSS."""
    now = datetime.now()

    days_html = ""
    if forecast_data:
        for day in forecast_data[:7]:
            is_today = day['date'] == now.strftime('%Y-%m-%d')
            day_emoji = weather_service.get_weather_emoji(day['description'])
            day_label = 'Today' if is_today else day['day_name']
            today_class = "today" if is_today else ""

            days_html += f"""
                <div class="forecast-day {today_class}">
                    <div class="forecast-day-label">{day_label}</div>
                    <div class="forecast-day-emoji">{day_emoji}</div>
                    <div class="forecast-day-temps"><b>{day['temp_max']}°</b> / {day['temp_min']}°</div>
                    <div class="forecast-day-rain">💧{day['rain_chance']}%</div>
                </div>
            """

    st.markdown(f"""
        <div class="forecast-card">
            <div class="card-title">📊 7-Day Weather Forecast</div>
            <div class="forecast-grid">{days_html}</div>
        </div>
    """, unsafe_allow_html=True)


def weather_alerts_card(alerts):
    """Render weather alerts section using pure CSS."""
    if not alerts:
        return

    alerts_html = "".join(f'<div style="font-size:0.82rem; color:{COLOR_SCHEME["muted"]}; margin-top:4px;">• {a}</div>' for a in alerts),
    st.markdown(f"""
        <div class="card">
            <div class="alert-box error" style="margin-bottom:12px;">⚠️ <b>Weather Alerts</b></div>
            {alerts_html[0] if isinstance(alerts_html, tuple) else alerts_html}
        </div>
    """, unsafe_allow_html=True)


def farming_recommendations_card(recommendations):
    """Render farming recommendations based on weather using pure CSS."""
    if not recommendations:
        return

    activities = [
        ("💧 Irrigation", recommendations['irrigation']),
        ("🧪 Spraying", recommendations['spraying']),
        ("🌾 Harvesting", recommendations['harvesting']),
        ("🌱 Planting", recommendations['planting']),
    ]

    rows_html = ""
    for activity_name, data in activities:
        status_colors = {'green': '#86efac', 'amber': '#fcd34d', 'red': '#fca5a5'}
        status_color = status_colors.get(data['color'], '#e2e8f0')

        rows_html += f"""
            <div class="recommendation-row">
                <div>
                    <div class="rec-activity">{activity_name}</div>
                    <div class="rec-advice">{data['advice']}</div>
                </div>
                <div class="rec-status" style="color:{status_color};">
                    <span class="badge b-{data['color']}">{data['status']}</span>
                </div>
            </div>
        """

    st.markdown(f"""
        <div class="card">
            <div class="card-title">🌾 Farming Recommendations</div>
            {rows_html}
        </div>
    """, unsafe_allow_html=True)


def weather_not_configured_card():
    """Render a card when weather API is not configured using pure CSS."""
    st.markdown(f"""
        <div class="card" style="text-align:center; padding:40px 20px;">
            <div class="alert-box warning" style="display:inline-block;">
                ⚠️ <b>Weather API Not Configured</b>
            </div>
            <div style="color:{COLOR_SCHEME['muted']}; margin-top:12px; font-size:0.88rem;">
                Add your OpenWeatherMap API key in <code>config.py</code> to enable real-time weather.
            </div>
        </div>
    """, unsafe_allow_html=True)


# =============================================================================
# CHART COMPONENTS  (Plotly charts stay as st.plotly_chart; wrappers are CSS)
# =============================================================================

def field_health_map():
    """Render the field health heatmap inside a CSS card."""
    x_labels = [f"Sec {i}" for i in range(1, 13)]
    y_labels = [f"Row {i}" for i in range(1, 9)]
    z_data = np.random.rand(8, 12)

    fig = go.Figure(data=go.Heatmap(
        z=z_data,
        x=x_labels,
        y=y_labels,
        colorscale=[[0, "#ef4444"], [0.5, "#f59e0b"], [1, "#22c55e"]],
        showscale=False
    ))
    fig.update_layout(
        height=300,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, visible=False),
        yaxis=dict(showgrid=False, visible=False)
    )

    st.markdown('<div class="card"><div class="card-title">Field Health Map</div>', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown(f"""
            <div style="display:flex; gap:16px; justify-content:center; font-size:0.78rem; color:{COLOR_SCHEME['muted']}; margin-top:8px;">
                <span>🟢 Healthy</span>
                <span>🟡 Warning</span>
                <span>🔴 Critical</span>
            </div>
        </div>
    """, unsafe_allow_html=True)


def top_harvests_card():
    """Render the top harvests list card using pure CSS."""
    items = [
        ("Rice (Sona Masoori)", "2,400 kg", "▲ 12%", "green"),
        ("Potato (Jyoti)", "1,850 kg", "▼ 5%", "red"),
        ("Tomato (Hybrid)", "1,200 kg", "▲ 8%", "green"),
        ("Wheat (Sharbati)", "900 kg", "▲ 2%", "green"),
    ]

    rows_html = ""
    for name, val, delta, color in items:
        rows_html += f"""
            <div class="harvest-row">
                <div>
                    <div class="harvest-name">{name}</div>
                    <div class="harvest-value">{val}</div>
                </div>
                <span class="badge b-{color}">{delta}</span>
            </div>
        """

    st.markdown(f"""
        <div class="card">
            <div class="card-title">Top Harvests</div>
            {rows_html}
        </div>
    """, unsafe_allow_html=True)


def yield_analysis_chart():
    """Render the yield analysis area chart inside a CSS card."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"]
    y1 = [30, 40, 35, 50, 49, 60, 70]
    y2 = [20, 25, 30, 28, 35, 40, 45]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=months, y=y1, fill='tozeroy', name='This Year', line=dict(color='#22c55e', width=3)))
    fig.add_trace(go.Scatter(x=months, y=y2, fill='tozeroy', name='Last Year', line=dict(color='#94a3b8', width=2, dash='dot')))

    fig = apply_dark_plotly(fig, height=250)
    fig.update_layout(legend=dict(orientation="h", y=1.05, x=0))

    st.markdown('<div class="card"><div class="card-title">Yield Analysis</div>', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


def seed_stock_levels_card():
    """Render the seed stock levels progress bars card using pure CSS."""
    stocks = [
        ("Tomato Seeds", 75, "#22c55e"),
        ("Potato Tubers", 45, "#f59e0b"),
        ("Wheat Grains", 20, "#ef4444"),
        ("Fertilizer Urea", 90, "#22c55e")
    ]

    items_html = ""
    for name, pct, color in stocks:
        items_html += f"""
            <div class="stock-item">
                <div class="stock-label">
                    <span>{name}</span>
                    <span style="color:{COLOR_SCHEME['muted']};">{pct}%</span>
                </div>
                <div class="stock-bar-bg">
                    <div class="stock-bar-fill" style="width:{pct}%; background:{color};"></div>
                </div>
            </div>
        """

    st.markdown(f"""
        <div class="card">
            <div class="card-title">Seed Stock Levels</div>
            {items_html}
        </div>
    """, unsafe_allow_html=True)


def revenue_split_donut():
    """Render the revenue split donut chart inside a CSS card."""
    fig = go.Figure(go.Pie(
        labels=["Sales", "Subsidies", "Services"],
        values=[65, 25, 10],
        hole=0.65,
        marker=dict(colors=['#22c55e', '#3b82f6', '#f59e0b']),
        textinfo='percent'
    ))
    fig.update_layout(
        height=230,
        showlegend=True,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        legend=dict(font=dict(color="#e5e7eb"))
    )

    st.markdown('<div class="card"><div class="card-title">Revenue Split</div>', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


def monthly_cashflow_chart():
    """Render the monthly cash flow bar chart inside a CSS card."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

    fig = go.Figure()
    fig.add_trace(go.Bar(name="Income", x=months, y=[58, 74, 82, 66, 83, 95], marker_color="#22c55e"))
    fig.add_trace(go.Bar(name="Expense", x=months, y=[38, 49, 63, 53, 55, 66], marker_color="#ef4444"))
    fig.update_layout(barmode="group", legend=dict(orientation="h", y=1.18, x=0.65))
    fig = apply_dark_plotly(fig)

    st.markdown('<div class="card"><div class="card-title">Monthly Cash Flow</div>', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


def expense_breakdown_donut():
    """Render the YTD expense breakdown donut chart inside a CSS card."""
    fig = go.Figure(go.Pie(
        labels=["Fertilizers", "Machinery", "Labor", "Utilities"],
        values=[40, 25, 20, 15],
        hole=0.7,
        marker=dict(colors=["#ef4444", "#f97316", "#f59e0b", "#3b82f6"]),
        textinfo="none"
    ))
    fig = apply_dark_plotly(fig, height=320)
    fig.update_layout(legend=dict(orientation="v", x=1.02, y=0.5))
    fig.add_annotation(text="<b>$82.4k</b><br>Total", x=0.5, y=0.5, showarrow=False, font=dict(color="#f9fafb", size=16))

    st.markdown('<div class="card"><div class="card-title">YTD Expense Breakdown</div>', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


# =============================================================================
# EMPTY STATE & RESULT DISPLAY  (pure CSS)
# =============================================================================

def empty_state(icon, message):
    """Render a centred empty-state placeholder using pure CSS."""
    st.markdown(f"""
        <div class="card" style="text-align:center; padding:40px;">
            <div style="font-size:3rem; margin-bottom:10px;">{icon}</div>
            <div style="color:{COLOR_SCHEME['muted']};">{message}</div>
        </div>
    """, unsafe_allow_html=True)


def result_display(title, value, badge_text="", badge_class="b-green"):
    """Render a centred result card using pure CSS."""
    badge_html = ""
    if badge_text:
        badge_html = f'<span class="badge {badge_class}" style="margin-top:8px;">{badge_text}</span>'

    st.markdown(f"""
        <div class="card" style="text-align:center; padding:24px;">
            <div style="font-size:0.82rem; color:{COLOR_SCHEME['muted']}; margin-bottom:4px;">{title}</div>
            <div style="font-size:1.8rem; font-weight:800; color:{COLOR_SCHEME['title']};">{value}</div>
            {badge_html}
        </div>
    """, unsafe_allow_html=True)


# =============================================================================
# PROGRESS BAR  (pure CSS)
# =============================================================================

def progress_bar(label, pct, color="green"):
    """Render a labelled progress bar using pure CSS."""
    bar_color = COLOR_SCHEME.get(color, COLOR_SCHEME['green'])
    st.markdown(f"""
        <div class="stock-item">
            <div class="stock-label">
                <span>{label}</span>
                <span style="color:{COLOR_SCHEME['muted']};">{pct}%</span>
            </div>
            <div class="stock-bar-bg">
                <div class="stock-bar-fill" style="width:{pct}%; background:{bar_color};"></div>
            </div>
        </div>
    """, unsafe_allow_html=True)


# =============================================================================
# NOTIFICATION ITEM  (pure CSS)
# =============================================================================

def notification_item(icon, title, message, time_str="", badge_text="", badge_kind="gray"):
    """Render a single notification row using pure CSS."""
    badge_html = ""
    if badge_text:
        badge_html = f'<div class="notif-badge"><span class="badge b-{badge_kind}">{badge_text}</span></div>'

    time_html = ""
    if time_str:
        time_html = f'<div class="notif-time">🕐 {time_str}</div>'

    st.markdown(f"""
        <div class="notification-row">
            <div class="notif-icon">{icon}</div>
            <div class="notif-body">
                <div class="notif-title">{title}</div>
                <div class="notif-msg">{message}</div>
                {time_html}
            </div>
            {badge_html}
        </div>
    """, unsafe_allow_html=True)