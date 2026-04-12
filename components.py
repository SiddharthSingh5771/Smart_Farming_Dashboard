# components.py
# Reusable UI Components for Smart Farming Dashboard

import streamlit as st
import streamlit.components.v1 as components
import plotly.graph_objects as go
import numpy as np
from datetime import datetime

# Color palette for consistent theming
COLOR_SCHEME = {
    "bg0"   : "#0b1020",
    "bg1"   : "#0f172a",
    "card"  : "rgba(255,255,255,0.06)",
    "border": "rgba(255,255,255,0.10)",
    "text"  : "#e5e7eb",
    "muted" : "#cbd5e1",
    "title" : "#f9fafb",
    "grid"  : "rgba(255,255,255,0.10)",
    "green" : "#22c55e",
    "amber" : "#f59e0b",
    "red"   : "#ef4444",
    "blue"  : "#3b82f6",
    "chip"  : "rgba(148,163,184,0.15)",
}


# =============================================================================
# TITLE COMPONENTS
# =============================================================================

def page_title(title, subtitle="", show_live=False):
    """Render a page title (largest size)."""
    live_html = (
        '<span class="live-indicator">'
        '<span class="live-dot"></span>LIVE</span>'
    ) if show_live else ""

    st.markdown(
        f'<div style="margin-bottom:16px;">'
        f'<h1 style="margin:0;font-size:2rem;'
        f'background:linear-gradient(to right,#4ade80,#22c55e);'
        f'-webkit-background-clip:text;-webkit-text-fill-color:transparent;'
        f'line-height:1.2;">{title}</h1>'
        f'<div style="color:{COLOR_SCHEME["muted"]};font-size:1rem;'
        f'display:flex;align-items:center;gap:10px;margin-top:5px;">'
        f'{subtitle}{live_html}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def section_title(title, icon=""):
    """Render a section title with icon support."""
    st.markdown(
        f'<div style="font-size:1.2rem;margin:20px 0 10px 0;'
        f'font-weight:600;color:{COLOR_SCHEME["title"]};">'
        f'{icon} {title}</div>',
        unsafe_allow_html=True,
    )


def spacer(height=20):
    """Add vertical spacing."""
    st.markdown(
        f'<div style="height:{height}px;"></div>',
        unsafe_allow_html=True,
    )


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
        color=COLOR_SCHEME["text"],
    )
    return fig


# =============================================================================
# CLOCK COMPONENTS
# =============================================================================

def render_realtime_clock():
    """Displays a real-time updating clock using embedded JavaScript (IST)."""
    clock_html = """<!DOCTYPE html>
<html>
<head>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap"
      rel="stylesheet">
<style>
* { margin:0; padding:0; box-sizing:border-box; }
body {
    font-family:'Inter',sans-serif;
    background:transparent;
    display:flex;
    justify-content:flex-end;
    align-items:center;
    height:100%;
}
.clock-container {
    text-align:right;
    padding:12px 24px;
    background:rgba(30,41,59,0.4);
    border-radius:16px;
    border:1px solid rgba(255,255,255,0.08);
    backdrop-filter:blur(10px);
    min-width:280px;
}
.date { font-size:16px; font-weight:500; color:#e2e8f0; margin-bottom:4px; white-space:nowrap; }
.time { font-size:28px; font-weight:800; color:#22c55e; letter-spacing:0.5px; margin:4px 0; font-variant-numeric:tabular-nums; white-space:nowrap; }
.day  { font-size:13px; font-weight:500; color:#94a3b8; margin-top:4px; white-space:nowrap; }
</style>
</head>
<body>
<div class="clock-container">
    <div class="date" id="date">Loading...</div>
    <div class="time" id="time">--:--:-- --</div>
    <div class="day"  id="day">Loading...</div>
</div>
<script>
function updateClock() {
    const now  = new Date(new Date().toLocaleString("en-US", {timeZone: "Asia/Kolkata"}));
    let hours  = now.getHours();
    const ampm = hours >= 12 ? 'PM' : 'AM';
    hours      = hours % 12 || 12;
    const mm   = String(now.getMinutes()).padStart(2,'0');
    const ss   = String(now.getSeconds()).padStart(2,'0');
    document.getElementById('time').textContent =
        String(hours).padStart(2,'0') + ':' + mm + ':' + ss + ' ' + ampm;
    document.getElementById('date').textContent =
        now.toLocaleDateString('en-IN',{year:'numeric',month:'long',day:'numeric'});
    document.getElementById('day').textContent =
        now.toLocaleDateString('en-IN',{weekday:'long'}) + ' (IST)';
}
updateClock();
setInterval(updateClock, 1000);
</script>
</body>
</html>"""
    components.html(clock_html, height=105)


# =============================================================================
# CARD COMPONENTS
# =============================================================================

def kpi_card(title, value, badge_text="", badge_kind="gray", footer=""):
    """Render a KPI card with title, value, badge, and footer."""
    badge_map = {
        "green": "b-green",
        "red"  : "b-red",
        "amber": "b-amber",
        "gray" : "b-gray",
        "blue" : "b-blue",
    }
    bclass = badge_map.get(badge_kind, "b-gray")
    st.markdown(
        f'<div class="card">'
        f'<div class="card-title">{title}</div>'
        f'<div class="kpi">{value}</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge {bclass}">{badge_text}</span></div>'
        f'<div class="sub">{footer}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def metric_card(icon, value, label):
    """Render a small metric card with icon, value, and label."""
    st.markdown(
        f'<div class="card" style="text-align:center;padding:15px 10px;">'
        f'<div style="font-size:1.5rem;">{icon}</div>'
        f'<div style="font-size:1.2rem;font-weight:700;'
        f'color:{COLOR_SCHEME["title"]};margin:5px 0;">{value}</div>'
        f'<div style="font-size:0.8rem;color:{COLOR_SCHEME["muted"]};">{label}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# =============================================================================
# WEATHER COMPONENTS
# =============================================================================

def weather_main_card(weather_data, weather_emoji):
    """Render the main weather display card."""
    st.markdown(
        f'<div class="card" style="margin-bottom:20px;">'
        f'<div style="display:flex;justify-content:space-between;align-items:flex-start;">'
        f'<div>'
        f'<div style="font-size:0.9rem;color:{COLOR_SCHEME["muted"]};'
        f'margin-bottom:5px;display:flex;align-items:center;gap:10px;">'
        f'&#128205; {weather_data["city_name"]}, {weather_data["country"]}'
        f'<span class="live-indicator"><span class="live-dot"></span>Real-time</span>'
        f'</div>'
        f'<div style="display:flex;align-items:center;gap:15px;">'
        f'<div style="font-size:4.5rem;">{weather_emoji}</div>'
        f'<div>'
        f'<div style="font-size:3.5rem;font-weight:800;'
        f'color:{COLOR_SCHEME["title"]};line-height:1;">'
        f'{weather_data["temperature"]}&#176;C</div>'
        f'<div style="font-size:1rem;color:{COLOR_SCHEME["muted"]};">'
        f'Feels like {weather_data["feels_like"]}&#176;C</div>'
        f'<div style="font-size:1.1rem;color:{COLOR_SCHEME["text"]};margin-top:5px;">'
        f'{weather_data["description"]}</div>'
        f'</div>'
        f'</div>'
        f'</div>'
        f'<div style="text-align:right;">'
        f'<div style="font-size:1rem;color:{COLOR_SCHEME["muted"]};">High / Low</div>'
        f'<div style="font-size:1.5rem;font-weight:700;color:{COLOR_SCHEME["title"]};">'
        f'{weather_data["temp_max"]}&#176; / {weather_data["temp_min"]}&#176;</div>'
        f'</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def weather_metrics_row(weather_data):
    """Render a row of weather metric cards."""
    w1, w2, w3, w4, w5, w6 = st.columns(6, gap="small")
    weather_metrics = [
        (w1, "💧", f"{weather_data['humidity']}%",       "Humidity"),
        (w2, "💨", f"{weather_data['wind_speed']} km/h", "Wind"),
        (w3, "👁️", f"{weather_data['visibility']} km",   "Visibility"),
        (w4, "🌡️", f"{weather_data['pressure']} hPa",    "Pressure"),
        (w5, "🌅", weather_data["sunrise"],               "Sunrise"),
        (w6, "🌇", weather_data["sunset"],                "Sunset"),
    ]
    for col, icon, value, label in weather_metrics:
        with col:
            metric_card(icon, value, label)


def weather_forecast_card(forecast_data, weather_service):
    """Render the 7-day weather forecast card."""
    now = datetime.now()

    # Compact standalone title card
    st.markdown(
        '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
        '<div class="card-title" style="margin:0;padding:0;">'
        '&#128202; 7-Day Weather Forecast</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    if forecast_data:
        forecast_cols = st.columns(len(forecast_data[:7]), gap="small")
        for i, day in enumerate(forecast_data[:7]):
            with forecast_cols[i]:
                is_today  = day["date"] == now.strftime("%Y-%m-%d")
                border    = (
                    f"2px solid {COLOR_SCHEME['green']}" if is_today
                    else f"1px solid {COLOR_SCHEME['border']}"
                )
                bg        = "rgba(34,197,94,0.1)" if is_today else "transparent"
                lbl_color = COLOR_SCHEME["green"] if is_today else COLOR_SCHEME["title"]
                day_label = "Today" if is_today else day["day_name"]
                day_emoji = weather_service.get_weather_emoji(day["description"])

                st.markdown(
                    f'<div style="text-align:center;padding:12px 5px;'
                    f'border-radius:12px;border:{border};background:{bg};">'
                    f'<div style="font-weight:700;color:{lbl_color};'
                    f'font-size:0.85rem;">{day_label}</div>'
                    f'<div style="font-size:0.75rem;color:{COLOR_SCHEME["muted"]};">'
                    f'{day["date_formatted"]}</div>'
                    f'<div style="font-size:1.8rem;margin:8px 0;">{day_emoji}</div>'
                    f'<div style="font-weight:700;color:{COLOR_SCHEME["title"]};">'
                    f'{day["temp_max"]}&#176;</div>'
                    f'<div style="color:{COLOR_SCHEME["muted"]};font-size:0.9rem;">'
                    f'{day["temp_min"]}&#176;</div>'
                    f'<div style="margin-top:6px;">'
                    f'<span style="font-size:0.7rem;color:{COLOR_SCHEME["blue"]};">'
                    f'&#128167;{day["rain_chance"]}%</span>'
                    f'</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )


def weather_alerts_card(alerts):
    """Render weather alerts section."""
    if not alerts:
        return

    alerts_html = "".join(
        f'<div style="font-size:0.85rem;color:{COLOR_SCHEME["muted"]};'
        f'padding:3px 0;">{alert}</div>'
        for alert in alerts
    )

    st.markdown(
        f'<div style="margin-top:1.2em;padding:12px 15px;'
        f'background:rgba(239,68,68,0.1);border-radius:10px;'
        f'border-left:4px solid {COLOR_SCHEME["red"]};">'
        f'<div style="font-weight:600;color:{COLOR_SCHEME["red"]};'
        f'font-size:0.9rem;margin-bottom:0.5em;">&#9888;&#65039; Weather Alerts</div>'
        f'{alerts_html}'
        f'</div>',
        unsafe_allow_html=True,
    )


def farming_recommendations_card(recommendations):
    """Render farming recommendations based on weather."""
    # Compact standalone title card
    st.markdown(
        '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
        '<div class="card-title" style="margin:0;padding:0;">'
        '&#127806; Farming Recommendations</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    if recommendations:
        activities = [
            ("&#128167; Irrigation", recommendations["irrigation"]),
            ("&#129514; Spraying",   recommendations["spraying"]),
            ("&#127806; Harvesting", recommendations["harvesting"]),
            ("&#127807; Planting",   recommendations["planting"]),
        ]
        badge_map = {"green": "b-green", "amber": "b-amber", "red": "b-red"}

        for activity_name, data in activities:
            bclass = badge_map.get(data["color"], "b-gray")
            st.markdown(
                f'<div style="padding:10px 0;'
                f'border-bottom:1px solid {COLOR_SCHEME["border"]};">'
                f'<div style="display:flex;justify-content:space-between;'
                f'align-items:center;">'
                f'<div style="font-weight:600;font-size:0.9rem;">{activity_name}</div>'
                f'<span class="badge {bclass}">{data["status"]}</span>'
                f'</div>'
                f'<div style="font-size:0.8rem;color:{COLOR_SCHEME["muted"]};'
                f'margin-top:4px;">{data["advice"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )


def weather_not_configured_card():
    """Render a card when weather API is not configured."""
    st.markdown(
        f'<div class="card" style="text-align:center;padding:40px 20px;'
        f'margin-bottom:20px;border:2px dashed {COLOR_SCHEME["amber"]};">'
        f'<div style="font-size:4rem;margin-bottom:15px;">&#9888;&#65039;</div>'
        f'<div style="font-size:1.3rem;font-weight:600;'
        f'color:{COLOR_SCHEME["title"]};margin-bottom:10px;">'
        f'Weather API Not Configured</div>'
        f'<div style="color:{COLOR_SCHEME["muted"]};max-width:500px;margin:0 auto;">'
        f'Add your OpenWeatherMap API key in <code>config.py</code> '
        f'to enable real-time weather.</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# =============================================================================
# CHART COMPONENTS
# =============================================================================

def field_health_map():
    """Render field health heatmap. Title in compact card; chart rendered below."""

    # Compact standalone title card
    st.markdown(
        '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
        '<div class="card-title" style="margin:0;padding:0;">Field Health Map</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    x_labels = [f"Sec {i}" for i in range(1, 13)]
    y_labels = [f"Row {i}" for i in range(1, 9)]
    rng      = np.random.default_rng(seed=42)
    z_data   = rng.random((8, 12))

    fig = go.Figure(data=go.Heatmap(
        z=z_data, x=x_labels, y=y_labels,
        colorscale=[[0, "#ef4444"], [0.5, "#f59e0b"], [1, "#22c55e"]],
        showscale=False,
    ))
    fig.update_layout(
        height=300,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, visible=False),
        yaxis=dict(showgrid=False, visible=False),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        f'<div style="display:flex;justify-content:center;gap:20px;'
        f'font-size:0.8rem;color:{COLOR_SCHEME["muted"]};margin-top:10px;">'
        f'<div style="display:flex;align-items:center;gap:6px;">'
        f'<span style="width:10px;height:10px;background:#22c55e;'
        f'border-radius:50%;display:inline-block;"></span>Healthy</div>'
        f'<div style="display:flex;align-items:center;gap:6px;">'
        f'<span style="width:10px;height:10px;background:#f59e0b;'
        f'border-radius:50%;display:inline-block;"></span>Warning</div>'
        f'<div style="display:flex;align-items:center;gap:6px;">'
        f'<span style="width:10px;height:10px;background:#ef4444;'
        f'border-radius:50%;display:inline-block;"></span>Critical</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def top_harvests_card():
    """Render the top harvests list as a single complete card."""
    items = [
        ("Rice (Sona Masoori)", "2,400 kg", "&#9650; 12%", "green"),
        ("Potato (Jyoti)",      "1,850 kg", "&#9660; 5%",  "red"),
        ("Tomato (Hybrid)",     "1,200 kg", "&#9650; 8%",  "green"),
        ("Wheat (Sharbati)",    "900 kg",   "&#9650; 2%",  "green"),
    ]

    rows = ""
    for name, val, delta, color in items:
        bclass = "b-green" if color == "green" else "b-red"
        rows += (
            f'<div style="display:flex;justify-content:space-between;'
            f'align-items:center;padding:12px 0;'
            f'border-bottom:1px solid rgba(255,255,255,0.05);">'
            f'<div>'
            f'<div style="font-weight:600;font-size:0.95rem;">{name}</div>'
            f'<div style="font-size:0.85rem;color:{COLOR_SCHEME["muted"]};">{val}</div>'
            f'</div>'
            f'<span class="badge {bclass}">{delta}</span>'
            f'</div>'
        )

    st.markdown(
        f'<div class="card">'
        f'<div class="card-title">Top Harvests</div>'
        f'{rows}'
        f'</div>',
        unsafe_allow_html=True,
    )


def yield_analysis_chart():
    """Render yield analysis chart. Title in compact card; chart rendered below."""

    # Compact standalone title card
    st.markdown(
        '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
        '<div class="card-title" style="margin:0;padding:0;">Yield Analysis</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"]
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=months, y=[30, 40, 35, 50, 49, 60, 70],
        fill="tozeroy", name="This Year",
        line=dict(color=COLOR_SCHEME["green"], width=3),
    ))
    fig.add_trace(go.Scatter(
        x=months, y=[20, 25, 30, 28, 35, 40, 45],
        fill="tozeroy", name="Last Year",
        line=dict(color=COLOR_SCHEME["chip"], width=2, dash="dot"),
    ))
    fig = apply_dark_plotly(fig, height=250)
    fig.update_layout(legend=dict(orientation="h", y=1.05, x=0))
    st.plotly_chart(fig, use_container_width=True)


def seed_stock_levels_card():
    """Render seed stock levels. Title in compact card; bars rendered below."""

    # Compact standalone title card
    st.markdown(
        '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
        '<div class="card-title" style="margin:0;padding:0;">Seed Stock Levels</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    stocks = [
        ("Tomato Seeds",    75, "green"),
        ("Potato Tubers",   45, "amber"),
        ("Wheat Grains",    20, "red"),
        ("DAP Fertilizer",  90, "blue"),
    ]

    for name, pct, color in stocks:
        progress_bar(name, pct, color)


def revenue_split_donut():
    """Render revenue split donut. Title in compact card; chart rendered below."""

    # Compact standalone title card
    st.markdown(
        '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
        '<div class="card-title" style="margin:0;padding:0;">Revenue Split</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    fig = go.Figure(go.Pie(
        labels=["Mandi Sales", "Govt Subsidies", "Services"],
        values=[65, 25, 10],
        hole=0.65,
        marker=dict(colors=[
            COLOR_SCHEME["green"],
            COLOR_SCHEME["blue"],
            COLOR_SCHEME["amber"],
        ]),
        textinfo="percent",
    ))
    fig.update_layout(
        height=230,
        showlegend=True,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        legend=dict(font=dict(color=COLOR_SCHEME["text"])),
    )
    st.plotly_chart(fig, use_container_width=True)


def monthly_cashflow_chart():
    """Render monthly cash flow chart. Title in compact card; chart rendered below."""

    # Compact standalone title card
    st.markdown(
        '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
        '<div class="card-title" style="margin:0;padding:0;">'
        'Monthly Cash Flow (&#8377; in Lakhs)</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="Income", x=months,
        y=[4.8, 6.2, 6.8, 5.5, 6.9, 7.9],
        marker_color=COLOR_SCHEME["green"],
    ))
    fig.add_trace(go.Bar(
        name="Expense", x=months,
        y=[3.2, 4.1, 5.2, 4.4, 4.6, 5.5],
        marker_color=COLOR_SCHEME["red"],
    ))
    fig.update_layout(
        barmode="group",
        legend=dict(orientation="h", y=1.1, x=0.6),
        margin=dict(t=20, b=20),
    )
    st.plotly_chart(apply_dark_plotly(fig), use_container_width=True)


def expense_breakdown_donut():
    """Render expense breakdown donut. Title in compact card; chart rendered below."""

    # Compact standalone title card
    st.markdown(
        '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
        '<div class="card-title" style="margin:0;padding:0;">YTD Expense Breakdown</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    fig = go.Figure(go.Pie(
        labels=["Fertilizers & Seeds", "Machinery", "Labour", "Electricity & Water"],
        values=[40, 25, 20, 15],
        hole=0.7,
        marker=dict(colors=[
            COLOR_SCHEME["red"], "#f97316",
            COLOR_SCHEME["amber"], COLOR_SCHEME["blue"],
        ]),
        textinfo="none",
    ))
    fig = apply_dark_plotly(fig, height=320)
    fig.update_layout(legend=dict(orientation="v", x=1.02, y=0.5))
    fig.add_annotation(
        text="<b>&#8377;68.7L</b><br>Total",
        x=0.5, y=0.5, showarrow=False,
        font=dict(color=COLOR_SCHEME["title"], size=16),
    )
    st.plotly_chart(fig, use_container_width=True)


# =============================================================================
# TRANSACTION TABLE COMPONENT
# =============================================================================

def recent_transactions_card(transactions=None):
    """Render a recent transactions table card.

    Args:
        transactions: Optional list of tuples:
            (description, category, date, amount_display, color)
            - color: 'green' for income, 'red' for expense
        Falls back to default Indian farm sample data when None.
    """
    if transactions is None:
        transactions = [
            ("Mandi Sale &#8211; Rice (Sona Masoori)",  "Income",    "Dec 15", "+&#8377;2,85,000", "green"),
            ("DAP Fertilizer &#8211; 50 bags",           "Expense",   "Dec 12", "-&#8377;67,500",   "red"),
            ("PM-KISAN Installment",                     "Subsidy",   "Dec 10", "+&#8377;6,000",    "green"),
            ("Diesel &#8211; Mahindra Tractor",          "Fuel",      "Dec 08", "-&#8377;12,400",   "red"),
            ("Labour Wages &#8211; Weekly",              "Labour",    "Dec 07", "-&#8377;45,000",   "red"),
            ("Mandi Sale &#8211; Wheat (Sharbati)",      "Income",    "Dec 05", "+&#8377;1,92,000", "green"),
            ("Electricity Bill &#8211; Borewell",        "Utility",   "Dec 03", "-&#8377;8,200",    "red"),
            ("Veterinary Visit &#8211; Cattle",          "Livestock", "Dec 01", "-&#8377;3,500",    "red"),
        ]

    # -------------------------------------------------------------------------
    # CATEGORY ICON MAPPING
    # -------------------------------------------------------------------------
    cat_icons = {
        "Income"   : "&#128200;",
        "Expense"  : "&#128181;",
        "Subsidy"  : "&#127793;",
        "Fuel"     : "&#9981;&#65039;",
        "Labour"   : "&#128119;",
        "Utility"  : "&#9889;",
        "Livestock": "&#128004;",
    }

    # -------------------------------------------------------------------------
    # CATEGORY BADGE COLOR MAPPING
    # -------------------------------------------------------------------------
    cat_colors = {
        "Income"   : "b-green",
        "Expense"  : "b-red",
        "Subsidy"  : "b-blue",
        "Fuel"     : "b-amber",
        "Labour"   : "b-amber",
        "Utility"  : "b-gray",
        "Livestock": "b-gray",
    }

    # -------------------------------------------------------------------------
    # TABLE HEADER
    # -------------------------------------------------------------------------
    header = (
        f'<div style="display:flex;padding:10px 0 10px 12px;'
        f'border-bottom:2px solid {COLOR_SCHEME["border"]};'
        f'font-size:0.78rem;color:{COLOR_SCHEME["muted"]};'
        f'font-weight:600;text-transform:uppercase;letter-spacing:0.5px;">'
        f'<div style="flex:3;">Description</div>'
        f'<div style="flex:1.2;text-align:center;">Category</div>'
        f'<div style="flex:1;text-align:center;">Date</div>'
        f'<div style="flex:1.2;text-align:right;">Amount</div>'
        f'</div>'
    )

    # -------------------------------------------------------------------------
    # TABLE ROWS
    # -------------------------------------------------------------------------
    rows = ""
    for desc, category, date, amount, color in transactions:
        amount_color = COLOR_SCHEME["green"] if color == "green" else COLOR_SCHEME["red"]
        icon         = cat_icons.get(category, "&#128196;")
        badge_class  = cat_colors.get(category, "b-gray")
        indicator    = COLOR_SCHEME["green"] if color == "green" else COLOR_SCHEME["red"]

        rows += (
            f'<div style="display:flex;align-items:center;'
            f'padding:12px 0 12px 12px;'
            f'border-bottom:1px solid rgba(255,255,255,0.04);'
            f'border-left:3px solid {indicator};'
            f'margin-left:-18px;">'

            # Description with category icon
            f'<div style="flex:3;display:flex;align-items:center;gap:10px;">'
            f'<span style="font-size:1.1rem;opacity:0.75;flex-shrink:0;">{icon}</span>'
            f'<div style="font-weight:600;color:{COLOR_SCHEME["title"]};'
            f'font-size:0.88rem;line-height:1.3;">{desc}</div>'
            f'</div>'

            # Category badge
            f'<div style="flex:1.2;text-align:center;">'
            f'<span class="badge {badge_class}" '
            f'style="font-size:0.68rem;padding:3px 10px;">{category}</span>'
            f'</div>'

            # Date
            f'<div style="flex:1;text-align:center;'
            f'color:{COLOR_SCHEME["muted"]};font-size:0.82rem;">{date}</div>'

            # Amount
            f'<div style="flex:1.2;text-align:right;font-weight:700;'
            f'color:{amount_color};font-size:0.92rem;'
            f'font-variant-numeric:tabular-nums;">{amount}</div>'

            f'</div>'
        )

    # -------------------------------------------------------------------------
    # FOOTER SUMMARY
    # -------------------------------------------------------------------------
    income_count  = sum(1 for _, _, _, _, c in transactions if c == "green")
    expense_count = sum(1 for _, _, _, _, c in transactions if c == "red")

    footer = (
        f'<div style="display:flex;justify-content:space-between;'
        f'align-items:center;padding:12px 0 2px 0;'
        f'border-top:1px solid {COLOR_SCHEME["border"]};margin-top:4px;">'
        f'<div style="display:flex;gap:16px;font-size:0.78rem;">'
        f'<span style="color:{COLOR_SCHEME["green"]};">'
        f'&#9650; {income_count} Income</span>'
        f'<span style="color:{COLOR_SCHEME["red"]};">'
        f'&#9660; {expense_count} Expenses</span>'
        f'</div>'
        f'<div style="font-size:0.75rem;color:{COLOR_SCHEME["muted"]};">'
        f'Showing {len(transactions)} transactions</div>'
        f'</div>'
    )

    # -------------------------------------------------------------------------
    # SINGLE COMPLETE CARD
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div class="card" style="padding:18px 18px 14px 18px;">'

        # Card title row
        f'<div style="display:flex;justify-content:space-between;'
        f'align-items:center;margin-bottom:14px;">'
        f'<div class="card-title" style="margin:0;">&#128203; Recent Transactions</div>'
        f'<span style="font-size:0.72rem;font-weight:400;'
        f'color:{COLOR_SCHEME["muted"]};">Latest first</span>'
        f'</div>'

        f'{header}'
        f'{rows}'
        f'{footer}'
        f'</div>',
        unsafe_allow_html=True,
    )


# =============================================================================
# CARD HELPERS
# =============================================================================

def card_start(title="", icon=""):
    """Render a decorative card header block."""
    title_html = (
        f'<div class="card-title">{icon} {title}</div>' if title else ""
    )
    st.markdown(
        f'<div class="card" style="margin-bottom:10px;padding:12px 16px;">'
        f'{title_html}</div>',
        unsafe_allow_html=True,
    )


# =============================================================================
# EMPTY STATE & RESULT DISPLAY
# =============================================================================

def empty_state(icon, message):
    """Render a centred empty-state placeholder."""
    st.markdown(
        f'<div style="text-align:center;padding:40px 20px;">'
        f'<div style="font-size:3rem;margin-bottom:14px;">{icon}</div>'
        f'<div style="color:{COLOR_SCHEME["muted"]};font-size:0.95rem;">'
        f'{message}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def result_display(title, value, badge_text="", badge_class="b-green"):
    """Render a centred result card (used after ML inference)."""
    st.markdown(
        f'<div style="text-align:center;padding:30px 20px;">'
        f'<div style="font-size:0.85rem;color:{COLOR_SCHEME["muted"]};'
        f'margin-bottom:10px;">{title}</div>'
        f'<div style="font-size:2.2rem;font-weight:800;'
        f'color:{COLOR_SCHEME["title"]};margin-bottom:14px;">{value}</div>'
        f'<span class="badge {badge_class}">{badge_text}</span>'
        f'</div>',
        unsafe_allow_html=True,
    )


# =============================================================================
# PROGRESS BAR
# =============================================================================

def progress_bar(label, pct, color="green"):
    """Render a labelled progress bar."""
    bar_color = COLOR_SCHEME.get(color, COLOR_SCHEME["green"])
    st.markdown(
        f'<div style="margin-bottom:14px;">'
        f'<div style="display:flex;justify-content:space-between;'
        f'font-size:0.88rem;margin-bottom:5px;">'
        f'<span>{label}</span>'
        f'<span style="font-weight:600;">{pct}%</span>'
        f'</div>'
        f'<div style="width:100%;height:12px;'
        f'background:rgba(255,255,255,0.08);border-radius:6px;overflow:hidden;">'
        f'<div style="width:{pct}%;height:100%;'
        f'background:{bar_color};border-radius:6px;"></div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# =============================================================================
# NOTIFICATION ITEM
# =============================================================================

def notification_item(
    icon, title, message, time_str="", badge_text="", badge_kind="gray"
):
    """Render a single notification row."""
    badge_map = {
        "green": "b-green", "red":  "b-red",
        "amber": "b-amber", "blue": "b-blue", "gray": "b-gray",
    }
    bclass     = badge_map.get(badge_kind, "b-gray")
    badge_html = (
        f'<span class="badge {bclass}">{badge_text}</span>'
        if badge_text else ""
    )
    st.markdown(
        f'<div style="display:flex;align-items:flex-start;gap:14px;'
        f'padding:12px 0;border-bottom:1px solid rgba(255,255,255,0.06);">'
        f'<div style="font-size:1.6rem;padding-top:2px;">{icon}</div>'
        f'<div style="flex:1;">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;">'
        f'<div style="font-weight:600;font-size:0.92rem;">{title}</div>'
        f'{badge_html}'
        f'</div>'
        f'<div style="color:{COLOR_SCHEME["muted"]};font-size:0.82rem;'
        f'margin-top:3px;">{message}</div>'
        f'<div style="color:{COLOR_SCHEME["chip"]};font-size:0.75rem;'
        f'margin-top:4px;">{time_str}</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )