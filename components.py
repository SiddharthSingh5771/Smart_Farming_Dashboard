# components.py
# Reusable UI Components for Smart Farming Dashboard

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
# TITLE COMPONENTS
# =============================================================================

def page_title(title, subtitle="", show_live=False):
    """Render a page title (largest size)."""
    live_html = """<span class="live-indicator">
    <span class="live-dot"></span>
    LIVE
</span>""" if show_live else ""
    
    html_str = f"""<div style="margin-bottom: 16px;"><h1 style="margin:0; font-size:2rem; background:linear-gradient(to right, #4ade80, #22c55e); -webkit-background-clip:text; -webkit-text-fill-color:transparent; line-height:1.2;">{title}</h1><div style="color:{COLOR_SCHEME['muted']}; font-size:1rem; display:flex; align-items:center; gap:10px; margin-top:5px;">{subtitle}{live_html}</div></div>"""
    st.markdown(html_str, unsafe_allow_html=True)


def section_title(title, icon=""):
    """Render a section title with icon support."""
    st.markdown(
        f"<div style='font-size: 1.2rem; margin: 20px 0 10px 0; font-weight: 600; color: {COLOR_SCHEME['title']};'>{icon} {title}</div>",
        unsafe_allow_html=True
    )


def spacer(height=20):
    """Add vertical spacing."""
    st.markdown(f"<div style='height: {height}px;'></div>", unsafe_allow_html=True)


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
# CLOCK COMPONENTS
# =============================================================================

def render_realtime_clock():
    """Displays a real-time updating clock using embedded JavaScript."""
    clock_html = """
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
                min-width: 280px;
            }
            .date {
                font-size: 16px;
                font-weight: 500;
                color: #e2e8f0;
                margin-bottom: 4px;
                white-space: nowrap;
            }
            .time {
                font-size: 28px;
                font-weight: 800;
                color: #22c55e;
                letter-spacing: 0.5px;
                margin: 4px 0;
                font-variant-numeric: tabular-nums;
                white-space: nowrap;
            }
            .day {
                font-size: 13px;
                font-weight: 500;
                color: #94a3b8;
                margin-top: 4px;
                white-space: nowrap;
            }
        </style>
    </head>
    <body>
        <div class="clock-container">
            <div class="date" id="date">Loading...</div>
            <div class="time" id="time">--:--:-- --</div>
            <div class="day" id="day">Loading...</div>
        </div>
        <script>
            function updateClock() {
                const now = new Date();
                let hours = now.getHours();
                const ampm = hours >= 12 ? 'PM' : 'AM';
                hours = hours % 12;
                hours = hours ? hours : 12;
                const minutes = String(now.getMinutes()).padStart(2, '0');
                const seconds = String(now.getSeconds()).padStart(2, '0');
                const timeString = '🕐 ' + String(hours).padStart(2, '0') + ':' + minutes + ':' + seconds + ' ' + ampm;
                const options = { year: 'numeric', month: 'long', day: 'numeric' };
                const dateString = '📅 ' + now.toLocaleDateString('en-US', options);
                const dayString = now.toLocaleDateString('en-US', { weekday: 'long' });
                document.getElementById('time').textContent = timeString;
                document.getElementById('date').textContent = dateString;
                document.getElementById('day').textContent = dayString;
            }
            updateClock();
            setInterval(updateClock, 1000);
        </script>
    </body>
    </html>
    """
    components.html(clock_html, height=105)


# =============================================================================
# CARD COMPONENTS
# =============================================================================

def kpi_card(title, value, badge_text="", badge_kind="gray", footer=""):
    """Render a KPI card with title, value, badge, and footer."""
    badge_classes = {
        "green": "b-green",
        "red": "b-red",
        "amber": "b-amber",
        "gray": "b-gray",
        "blue": "b-blue"
    }
    bclass = badge_classes.get(badge_kind, "b-gray")

    st.markdown(
        f"""
        <div class="card">
            <div class="card-title">{title}</div>
            <div class="kpi">{value}</div>
            <div style="margin-top:10px;"><span class="badge {bclass}">{badge_text}</span></div>
            <div class="sub">{footer}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(icon, value, label):
    """Render a small metric card with icon, value, and label."""
    html_content = f"""<div class="card" style="text-align: center; padding: 15px 10px;">
    <div style="font-size: 1.5rem;">{icon}</div>
    <div style="font-size: 1.2rem; font-weight: 700; color: {COLOR_SCHEME['title']}; margin: 5px 0;">{value}</div>
    <div style="font-size: 0.8rem; color: {COLOR_SCHEME['muted']};">{label}</div>
</div>"""
    st.markdown(html_content, unsafe_allow_html=True)


# =============================================================================
# WEATHER COMPONENTS
# =============================================================================

def weather_main_card(weather_data, weather_emoji):
    """Render the main weather display card."""
    st.markdown(
        f"""
        <div class="card" style="margin-bottom: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                <div>
                    <div style="font-size: 0.9rem; color: {COLOR_SCHEME['muted']}; margin-bottom: 5px; display: flex; align-items: center; gap: 10px;">
                        📍 {weather_data['city_name']}, {weather_data['country']}
                        <span class="live-indicator">
                            <span class="live-dot"></span>
                            Real-time
                        </span>
                    </div>
                    <div style="display: flex; align-items: center; gap: 15px;">
                        <div style="font-size: 4.5rem;">{weather_emoji}</div>
                        <div>
                            <div style="font-size: 3.5rem; font-weight: 800; color: {COLOR_SCHEME['title']}; line-height: 1;">
                                {weather_data['temperature']}°C
                            </div>
                            <div style="font-size: 1rem; color: {COLOR_SCHEME['muted']};">
                                Feels like {weather_data['feels_like']}°C
                            </div>
                            <div style="font-size: 1.1rem; color: {COLOR_SCHEME['text']}; margin-top: 5px;">
                                {weather_data['description']}
                            </div>
                        </div>
                    </div>
                </div>
                <div style="text-align: right;">
                    <div style="font-size: 1rem; color: {COLOR_SCHEME['muted']};">High / Low</div>
                    <div style="font-size: 1.5rem; font-weight: 700; color: {COLOR_SCHEME['title']};">
                        {weather_data['temp_max']}° / {weather_data['temp_min']}°
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def weather_metrics_row(weather_data):
    """Render a row of weather metric cards."""
    w1, w2, w3, w4, w5, w6 = st.columns(6, gap="small")

    weather_metrics = [
        (w1, "💧", f"{weather_data['humidity']}%", "Humidity"),
        (w2, "💨", f"{weather_data['wind_speed']} km/h", "Wind"),
        (w3, "👁️", f"{weather_data['visibility']} km", "Visibility"),
        (w4, "🌡️", f"{weather_data['pressure']} hPa", "Pressure"),
        (w5, "🌅", weather_data['sunrise'], "Sunrise"),
        (w6, "🌇", weather_data['sunset'], "Sunset"),
    ]

    for col, icon, value, label in weather_metrics:
        with col:
            metric_card(icon, value, label)


def weather_forecast_card(forecast_data, weather_service):
    """Render the 7-day weather forecast card."""
    now = datetime.now()
    
    st.markdown(
        """
        <div class='card' style='padding:12px 16px; margin-bottom:10px;'>
        <div class='card-title' style='margin-bottom:10px;'>📊 7-Day Weather Forecast</div>
        """,
        unsafe_allow_html=True
    )

    if forecast_data:
        forecast_cols = st.columns(len(forecast_data[:7]), gap="small")

        for i, day in enumerate(forecast_data[:7]):
            with forecast_cols[i]:
                is_today = day['date'] == now.strftime('%Y-%m-%d')
                border = f"2px solid {COLOR_SCHEME['green']}" if is_today else f"1px solid {COLOR_SCHEME['border']}"
                bg = "rgba(34,197,94,0.1)" if is_today else "transparent"
                day_emoji = weather_service.get_weather_emoji(day['description'])

                html_content = f"""<div style="text-align: center; padding: 12px 5px; border-radius: 12px; border: {border}; background: {bg};">
    <div style="font-weight: 700; color: {COLOR_SCHEME['green'] if is_today else COLOR_SCHEME['title']}; font-size: 0.85rem;">{'Today' if is_today else day['day_name']}</div>
    <div style="font-size: 0.75rem; color: {COLOR_SCHEME['muted']};">{day['date_formatted']}</div>
    <div style="font-size: 1.8rem; margin: 8px 0;">{day_emoji}</div>
    <div style="font-weight: 700; color: {COLOR_SCHEME['title']};">{day['temp_max']}°</div>
    <div style="color: {COLOR_SCHEME['muted']}; font-size: 0.9rem;">{day['temp_min']}°</div>
    <div style="margin-top: 6px;">
        <span style="font-size: 0.7rem; color: {COLOR_SCHEME['blue']};">💧{day['rain_chance']}%</span>
    </div>
</div>"""
                st.markdown(html_content, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


def weather_alerts_card(alerts):
    """Render weather alerts section."""
    if not alerts:
        return
    
    alerts_html = "".join(
        f'<div style="font-size: 0.85rem; color: {COLOR_SCHEME["muted"]}; padding: 3px 0;">{alert}</div>'
        for alert in alerts
    )
    
    st.markdown(
        f"""
        <div style="margin-top: 1.2em; padding: 12px 15px; background: rgba(239,68,68,0.1);
        border-radius: 10px; border-left: 4px solid {COLOR_SCHEME['red']};">
            <div style="font-weight: 600; color: {COLOR_SCHEME['red']}; font-size: 0.9rem; margin-bottom: 0.5em;">
                ⚠️ Weather Alerts
            </div>
            {alerts_html}
        </div>
        """,
        unsafe_allow_html=True
    )


def farming_recommendations_card(recommendations):
    """Render farming recommendations based on weather."""
    st.markdown(
        f"""
        <div class='card' style='padding:12px 16px; margin-bottom:10px;'>
        <div class='card-title' style='margin-bottom:0;'>🌾 Farming Recommendations</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if recommendations:
        activities = [
            ("💧 Irrigation", recommendations['irrigation']),
            ("🧪 Spraying", recommendations['spraying']),
            ("🌾 Harvesting", recommendations['harvesting']),
            ("🌱 Planting", recommendations['planting']),
        ]

        for activity_name, data in activities:
            badge_class = {
                'green': 'b-green',
                'amber': 'b-amber',
                'red': 'b-red'
            }.get(data['color'], 'b-gray')

            st.markdown(
                f"""
                <div style="padding: 10px 0; border-bottom: 1px solid {COLOR_SCHEME['border']};">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div style="font-weight: 600; font-size: 0.9rem;">{activity_name}</div>
                        <span class="badge {badge_class}">{data['status']}</span>
                    </div>
                    <div style="font-size: 0.8rem; color: {COLOR_SCHEME['muted']}; margin-top: 4px;">{data['advice']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("</div>", unsafe_allow_html=True)


def weather_not_configured_card():
    """Render a card when weather API is not configured."""
    st.markdown(
        f"""
        <div class="card" style="text-align: center; padding: 40px 20px; margin-bottom: 20px; border: 2px dashed {COLOR_SCHEME['amber']};">
            <div style="font-size: 4rem; margin-bottom: 15px;">⚠️</div>
            <div style="font-size: 1.3rem; font-weight: 600; color: {COLOR_SCHEME['title']}; margin-bottom: 10px;">
                Weather API Not Configured
            </div>
            <div style="color: {COLOR_SCHEME['muted']}; max-width: 500px; margin: 0 auto;">
                Add your OpenWeatherMap API key in <code>config.py</code> to enable real-time weather.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =============================================================================
# CHART COMPONENTS
# =============================================================================

def field_health_map():
    """Render the field health heatmap."""
    st.markdown(
        """
        <div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title' style='margin-bottom:0;'>Field Health Map</div>
        </div>
        """,
        unsafe_allow_html=True
    )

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
    st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        f"""
        <div style="display:flex; justify-content:center; gap:20px; font-size:0.8rem; color:{COLOR_SCHEME['muted']}; margin-top:10px;">
            <div style="display:flex; align-items:center; gap:6px;">
                <span style="width:10px; height:10px; background:#22c55e; border-radius:50%;"></span> Healthy
            </div>
            <div style="display:flex; align-items:center; gap:6px;">
                <span style="width:10px; height:10px; background:#f59e0b; border-radius:50%;"></span> Warning
            </div>
            <div style="display:flex; align-items:center; gap:6px;">
                <span style="width:10px; height:10px; background:#ef4444; border-radius:50%;"></span> Critical
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("</div>", unsafe_allow_html=True)


def top_harvests_card():
    """Render the top harvests list card."""
    st.markdown(
        """
        <div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title' style='margin-bottom:0;'>Top Harvests</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    items = [
        ("Rice (Sona Masoori)", "2,400 kg", "▲ 12%", "green"),
        ("Potato (Jyoti)", "1,850 kg", "▼ 5%", "red"),
        ("Tomato (Hybrid)", "1,200 kg", "▲ 8%", "green"),
        ("Wheat (Sharbati)", "900 kg", "▲ 2%", "green"),
    ]
    
    for name, val, delta, color in items:
        badge_cls = "b-green" if color == "green" else "b-red"
        st.markdown(
            f"""
            <div style="display:flex; justify-content:space-between; align-items:center;
                        padding:12px 0; border-bottom:1px solid rgba(255,255,255,0.05);">
                <div>
                    <div style="font-weight:600; font-size:0.95rem;">{name}</div>
                    <div style="font-size:0.85rem; color:{COLOR_SCHEME['muted']};">{val}</div>
                </div>
                <div class="badge {badge_cls}">{delta}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("</div>", unsafe_allow_html=True)


def yield_analysis_chart():
    """Render the yield analysis area chart."""
    st.markdown(
        """
        <div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title' style='margin-bottom:0;'>Yield Analysis</div>
        """,
        unsafe_allow_html=True
    )

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"]
    y1 = [30, 40, 35, 50, 49, 60, 70]
    y2 = [20, 25, 30, 28, 35, 40, 45]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=months,
        y=y1,
        fill='tozeroy',
        name='This Year',
        line=dict(color=COLOR_SCHEME['green'], width=3)
    ))
    fig.add_trace(go.Scatter(
        x=months,
        y=y2,
        fill='tozeroy',
        name='Last Year',
        line=dict(color=COLOR_SCHEME['chip'], width=2, dash='dot')
    ))

    fig = apply_dark_plotly(fig, height=250)
    fig.update_layout(legend=dict(orientation="h", y=1.05, x=0))
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


def seed_stock_levels_card():
    """Render the seed stock levels progress bars card."""
    st.markdown(
        """
        <div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title' style='margin-bottom:0;'>Seed Stock Levels</div>
        """,
        unsafe_allow_html=True
    )

    stocks = [
        ("Tomato Seeds", 75, "green"),
        ("Potato Tubers", 45, "amber"),
        ("Wheat Grains", 20, "red"),
        ("Fertilizer Urea", 90, "blue")
    ]

    for name, pct, color in stocks:
        bg_color = COLOR_SCHEME.get(color, COLOR_SCHEME['green'])
        st.markdown(
            f"""
            <div style="margin-bottom:16px;">
                <div style="display:flex; justify-content:space-between; font-size:0.9rem; margin-bottom:6px;">
                    <span>{name}</span><span style="font-weight:600;">{pct}%</span>
                </div>
                <div style="width:100%; height:15px; background:rgba(255,255,255,0.1); border-radius:4px; overflow:hidden;">
                    <div style="width:{pct}%; height:100%; background:{bg_color}; border-radius:4px;"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    st.markdown("</div>", unsafe_allow_html=True)


def revenue_split_donut():
    """Render the revenue split donut chart."""
    st.markdown(
        """
        <div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title' style='margin-bottom:0;'>Revenue Split</div>
        """,
        unsafe_allow_html=True
    )

    fig = go.Figure(go.Pie(
        labels=["Sales", "Subsidies", "Services"],
        values=[65, 25, 10],
        hole=0.65,
        marker=dict(colors=[COLOR_SCHEME['green'], COLOR_SCHEME['blue'], COLOR_SCHEME['amber']]),
        textinfo='percent'
    ))
    fig.update_layout(
        height=230, 
        showlegend=True,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="rgba(0,0,0,0)",
        legend=dict(font=dict(color=COLOR_SCHEME["text"]))
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


def monthly_cashflow_chart():
    """Render the monthly cash flow bar chart."""

    # OPEN CARD (do NOT close here)
    st.markdown(
        """
        <div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title' style='margin-bottom:10px;'>Monthly Cash Flow</div>
        """,
        unsafe_allow_html=True
    )

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

    fig = go.Figure()

    fig.add_trace(go.Bar(
        name="Income",
        x=months,
        y=[58, 74, 82, 66, 83, 95],
        marker_color=COLOR_SCHEME["green"]
    ))

    fig.add_trace(go.Bar(
        name="Expense",
        x=months,
        y=[38, 49, 63, 53, 55, 66],
        marker_color=COLOR_SCHEME["red"]
    ))

    fig.update_layout(
        barmode="group",
        legend=dict(orientation="h", y=1.1, x=0.6),
        margin=dict(t=20, b=20)  # controls spacing inside chart
    )

    st.plotly_chart(apply_dark_plotly(fig), use_container_width=True)

    # CLOSE CARD HERE ✅
    st.markdown("</div>", unsafe_allow_html=True)


def expense_breakdown_donut():
    """Render the YTD expense breakdown donut chart."""
    st.markdown(
        f"""<div class='card'><div class='card-title'>YTD Expense Breakdown</div>""",
        unsafe_allow_html=True
    )

    fig = go.Figure(go.Pie(
        labels=["Fertilizers", "Machinery", "Labor", "Utilities"],
        values=[40, 25, 20, 15],
        hole=0.7,
        marker=dict(colors=[COLOR_SCHEME["red"], "#f97316", COLOR_SCHEME["amber"], COLOR_SCHEME["blue"]]),
        textinfo="none"
    ))
    fig = apply_dark_plotly(fig, height=320)
    fig.update_layout(legend=dict(orientation="v", x=1.02, y=0.5))
    fig.add_annotation(
        text="<b>$82.4k</b><br>Total",
        x=0.5,
        y=0.5,
        showarrow=False,
        font=dict(color=COLOR_SCHEME["title"], size=16)
    )

    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


# =============================================================================
# CARD HELPERS (open / close pattern)
# =============================================================================

def card_start(title="", icon=""):
    """Render the opening of a card section with a header.
    
    NOTE: In Streamlit, each st.markdown() call creates an isolated DOM node.
    card_start/card_end do NOT nest real HTML. They just render decorative
    header blocks. The actual card background must be achieved with
    st.container(border=True) or inline HTML in a single st.markdown() call.
    """
    title_html = f"<div class='card-title'>{icon} {title}</div>" if title else ""
    st.markdown(
        f"<div class='card' style='margin-bottom:10px; padding:12px 16px;'>{title_html}</div>",
        unsafe_allow_html=True,
    )


def card_end():
    """Visual spacer after a card_start section. No-op for layout purposes."""
    pass


# =============================================================================
# EMPTY STATE & RESULT DISPLAY
# =============================================================================

def empty_state(icon, message):
    """Render a centred empty-state placeholder."""
    st.markdown(
        f"""
        <div style="text-align:center; padding:40px 20px;">
            <div style="font-size:3rem; margin-bottom:14px;">{icon}</div>
            <div style="color:{COLOR_SCHEME['muted']}; font-size:0.95rem;">{message}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def result_display(title, value, badge_text="", badge_class="b-green"):
    """Render a centred result card (used after ML inference)."""
    st.markdown(
        f"""
        <div style="text-align:center; padding:30px 20px;">
            <div style="font-size:0.85rem; color:{COLOR_SCHEME['muted']}; margin-bottom:10px;">
                {title}
            </div>
            <div style="font-size:2.2rem; font-weight:800; color:{COLOR_SCHEME['title']};
                        margin-bottom:14px;">
                {value}
            </div>
            <span class="badge {badge_class}">{badge_text}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


# =============================================================================
# PROGRESS BAR
# =============================================================================

def progress_bar(label, pct, color="green"):
    """Render a labelled progress bar."""
    bar_color = COLOR_SCHEME.get(color, COLOR_SCHEME["green"])
    st.markdown(
        f"""
        <div style="margin-bottom:14px;">
            <div style="display:flex; justify-content:space-between; font-size:0.88rem; margin-bottom:5px;">
                <span>{label}</span><span style="font-weight:600;">{pct}%</span>
            </div>
            <div style="width:100%; height:12px; background:rgba(255,255,255,0.08);
                        border-radius:6px; overflow:hidden;">
                <div style="width:{pct}%; height:100%; background:{bar_color}; border-radius:6px;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# =============================================================================
# NOTIFICATION ITEM
# =============================================================================

def notification_item(icon, title, message, time_str="", badge_text="", badge_kind="gray"):
    """Render a single notification row."""
    badge_classes = {
        "green": "b-green", "red": "b-red",
        "amber": "b-amber", "blue": "b-blue", "gray": "b-gray",
    }
    bclass = badge_classes.get(badge_kind, "b-gray")
    badge_html = f'<span class="badge {bclass}">{badge_text}</span>' if badge_text else ""

    st.markdown(
        f"""
        <div style="display:flex; align-items:flex-start; gap:14px; padding:12px 0;
                    border-bottom:1px solid rgba(255,255,255,0.06);">
            <div style="font-size:1.6rem; padding-top:2px;">{icon}</div>
            <div style="flex:1;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <div style="font-weight:600; font-size:0.92rem;">{title}</div>
                    {badge_html}
                </div>
                <div style="color:{COLOR_SCHEME['muted']}; font-size:0.82rem; margin-top:3px;">{message}</div>
                <div style="color:{COLOR_SCHEME['chip']}; font-size:0.75rem; margin-top:4px;">{time_str}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )