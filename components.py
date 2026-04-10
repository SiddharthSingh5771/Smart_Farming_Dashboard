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
# TITLE COMPONENTS - USING NATIVE STREAMLIT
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


def page_title(title, subtitle="", show_live=False):
    """Render a page title using native Streamlit components."""
    
    # Title with gradient - use st.html() if available (Streamlit 1.33+)
    try:
        st.html(f'''
            <h1 style="margin:0;font-size:2rem;background:linear-gradient(to right,#4ade80,#22c55e);
                       -webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1.2;">
                {title}
            </h1>
        ''')
    except AttributeError:
        # Fallback for older Streamlit versions
        st.markdown(f"## :green[{title}]")
    
    # Subtitle with optional LIVE indicator
    if subtitle or show_live:
        cols = st.columns([10, 1]) if show_live else [st.container()]
        
        if subtitle:
            with cols[0] if show_live else cols[0]:
                st.caption(subtitle)
        
        if show_live:
            with cols[1]:
                st.success("● LIVE", icon=None)


def section_title(title, icon=""):
    """Render a section title."""
    display_text = f"{icon} {title}" if icon else title
    st.subheader(display_text)


def spacer(height=20):
    """Add vertical spacing."""
    st.write("")
    if height > 30:
        st.write("")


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
# CLOCK COMPONENT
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
                min-width: 280px;
            }
            .date { font-size: 16px; font-weight: 500; color: #e2e8f0; margin-bottom: 4px; white-space: nowrap; }
            .time { font-size: 28px; font-weight: 800; color: #22c55e; letter-spacing: 0.5px; margin: 4px 0; font-variant-numeric: tabular-nums; white-space: nowrap; }
            .day { font-size: 13px; font-weight: 500; color: #94a3b8; margin-top: 4px; white-space: nowrap; }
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
# KPI CARD - USING st.metric + st.container
# =============================================================================

def kpi_card(title, value, badge_text="", badge_kind="gray", footer=""):
    """Render a KPI card using native Streamlit components."""
    
    with st.container(border=True):
        st.markdown(f"<div style='font-size:0.9rem; font-weight:600; color:{COLOR_SCHEME['muted']}; margin-bottom:5px;'>{title}</div>", unsafe_allow_html=True)
        st.markdown(f"<div style='font-size:1.8rem; font-weight:800; color:{COLOR_SCHEME['title']}; line-height:1;'>{value}</div>", unsafe_allow_html=True)
        
        if badge_text:
            badge_colors = {
                "green": "🟢",
                "red": "🔴", 
                "amber": "🟡",
                "blue": "🔵",
                "gray": "⚪"
            }
            emoji = badge_colors.get(badge_kind, "⚪")
            st.markdown(f"<div style='font-size:0.8rem; color:{COLOR_SCHEME['muted']}; margin-top:8px;'>{emoji} {badge_text}</div>", unsafe_allow_html=True)
        
        if footer:
            st.markdown(f"<div style='font-size:0.75rem; color:{COLOR_SCHEME['muted']}; margin-top:5px; opacity:0.8;'>{footer}</div>", unsafe_allow_html=True)


def metric_card(icon, value, label):
    """Render a small metric card."""
    with st.container(border=True):
        st.markdown(f"""
            <div style='text-align:center; display:flex; flex-direction:column; justify-content:center; height:100%;'>
                <div style='font-size:1.5rem; margin-bottom:8px;'>{icon}</div>
                <div style='font-size:1.2rem; font-weight:700; color:{COLOR_SCHEME['title']};'>{value}</div>
                <div style='font-size:0.8rem; color:{COLOR_SCHEME['muted']}; margin-top:4px;'>{label}</div>
            </div>
        """, unsafe_allow_html=True)


# =============================================================================
# WEATHER COMPONENTS
# =============================================================================

def weather_main_card(weather_data, weather_emoji):
    """Render the main weather display card."""
    with st.container(border=True):
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.caption(f"📍 {weather_data['city_name']}, {weather_data['country']} 🟢 Real-time")
            
            wcol1, wcol2 = st.columns([1, 3])
            with wcol1:
                st.markdown(f"<div style='font-size:4rem;'>{weather_emoji}</div>", unsafe_allow_html=True)
            with wcol2:
                st.markdown(f"### {weather_data['temperature']}°C")
                st.caption(f"Feels like {weather_data['feels_like']}°C")
                st.write(weather_data['description'])
        
        with col2:
            st.caption("High / Low")
            st.markdown(f"**{weather_data['temp_max']}° / {weather_data['temp_min']}°**")


def weather_metrics_row(weather_data):
    """Render a row of weather metric cards."""
    cols = st.columns(6)
    
    metrics = [
        ("💧", f"{weather_data['humidity']}%", "Humidity"),
        ("💨", f"{weather_data['wind_speed']} km/h", "Wind"),
        ("👁️", f"{weather_data['visibility']} km", "Visibility"),
        ("🌡️", f"{weather_data['pressure']} hPa", "Pressure"),
        ("🌅", weather_data['sunrise'], "Sunrise"),
        ("🌇", weather_data['sunset'], "Sunset"),
    ]
    
    for col, (icon, value, label) in zip(cols, metrics):
        with col:
            with st.container(border=True):
                st.markdown(f"""
                    <div style='text-align:center; display:flex; flex-direction:column; justify-content:center; height:100%;'>
                        <div style='font-size:1.3rem; margin-bottom:6px;'>{icon}</div>
                        <div style='font-size:1rem; font-weight:700; color:{COLOR_SCHEME['title']};'>{value}</div>
                        <div style='font-size:0.75rem; color:{COLOR_SCHEME['muted']}; margin-top:2px;'>{label}</div>
                    </div>
                """, unsafe_allow_html=True)


def weather_forecast_card(forecast_data, weather_service):
    """Render the 7-day weather forecast card."""
    now = datetime.now()
    
    with st.container(border=True):
        st.markdown("**📊 7-Day Weather Forecast**")
        
        if forecast_data:
            cols = st.columns(len(forecast_data[:7]))
            
            for col, day in zip(cols, forecast_data[:7]):
                with col:
                    is_today = day['date'] == now.strftime('%Y-%m-%d')
                    day_emoji = weather_service.get_weather_emoji(day['description'])
                    day_label = 'Today' if is_today else day['day_name']
                    
                    if is_today:
                        st.success(day_label)
                    else:
                        st.caption(day_label)
                    
                    st.markdown(f"<div style='text-align:center;font-size:1.5rem;'>{day_emoji}</div>", unsafe_allow_html=True)
                    st.markdown(f"<div style='text-align:center;'><b>{day['temp_max']}°</b> / {day['temp_min']}°</div>", unsafe_allow_html=True)
                    st.caption(f"💧{day['rain_chance']}%")


def weather_alerts_card(alerts):
    """Render weather alerts section."""
    if not alerts:
        return
    
    with st.container(border=True):
        st.error("⚠️ **Weather Alerts**")
        for alert in alerts:
            st.caption(f"• {alert}")


def farming_recommendations_card(recommendations):
    """Render farming recommendations based on weather."""
    if not recommendations:
        return
    
    with st.container(border=True):
        st.markdown("**🌾 Farming Recommendations**")
        
        activities = [
            ("💧 Irrigation", recommendations['irrigation']),
            ("🧪 Spraying", recommendations['spraying']),
            ("🌾 Harvesting", recommendations['harvesting']),
            ("🌱 Planting", recommendations['planting']),
        ]
        
        for activity_name, data in activities:
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(activity_name)
                st.caption(data['advice'])
            with col2:
                status_colors = {'green': '🟢', 'amber': '🟡', 'red': '🔴'}
                emoji = status_colors.get(data['color'], '⚪')
                st.write(f"{emoji} {data['status']}")
            
            st.divider()


def weather_not_configured_card():
    """Render a card when weather API is not configured."""
    with st.container(border=True):
        st.warning("⚠️ **Weather API Not Configured**")
        st.write("Add your OpenWeatherMap API key in `config.py` to enable real-time weather.")


# =============================================================================
# CHART COMPONENTS
# =============================================================================

def field_health_map():
    """Render the field health heatmap."""
    with st.container(border=True):
        st.markdown("**Field Health Map**")
        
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
        
        # Legend
        lcol1, lcol2, lcol3 = st.columns(3)
        lcol1.caption("🟢 Healthy")
        lcol2.caption("🟡 Warning")
        lcol3.caption("🔴 Critical")


def top_harvests_card():
    """Render the top harvests list card."""
    with st.container(border=True):
        st.markdown("**Top Harvests**")
        
        items = [
            ("Rice (Sona Masoori)", "2,400 kg", "▲ 12%", "green"),
            ("Potato (Jyoti)", "1,850 kg", "▼ 5%", "red"),
            ("Tomato (Hybrid)", "1,200 kg", "▲ 8%", "green"),
            ("Wheat (Sharbati)", "900 kg", "▲ 2%", "green"),
        ]
        
        for name, val, delta, color in items:
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(name)
                st.caption(val)
            with col2:
                if color == "green":
                    st.success(delta)
                else:
                    st.error(delta)
            st.divider()


def yield_analysis_chart():
    """Render the yield analysis area chart."""
    with st.container(border=True):
        st.markdown("**Yield Analysis**")
        
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul"]
        y1 = [30, 40, 35, 50, 49, 60, 70]
        y2 = [20, 25, 30, 28, 35, 40, 45]

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=months, y=y1, fill='tozeroy', name='This Year', line=dict(color='#22c55e', width=3)))
        fig.add_trace(go.Scatter(x=months, y=y2, fill='tozeroy', name='Last Year', line=dict(color='#94a3b8', width=2, dash='dot')))

        fig = apply_dark_plotly(fig, height=250)
        fig.update_layout(legend=dict(orientation="h", y=1.05, x=0))
        
        st.plotly_chart(fig, use_container_width=True)


def seed_stock_levels_card():
    """Render the seed stock levels progress bars card."""
    with st.container(border=True):
        st.markdown("**Seed Stock Levels**")
        
        stocks = [
            ("Tomato Seeds", 75),
            ("Potato Tubers", 45),
            ("Wheat Grains", 20),
            ("Fertilizer Urea", 90)
        ]
        
        for name, pct in stocks:
            st.write(name)
            st.progress(pct / 100)
            st.caption(f"{pct}%")


def revenue_split_donut():
    """Render the revenue split donut chart."""
    with st.container(border=True):
        st.markdown("**Revenue Split**")
        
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
        
        st.plotly_chart(fig, use_container_width=True)


def monthly_cashflow_chart():
    """Render the monthly cash flow bar chart."""
    with st.container(border=True):
        st.markdown("**Monthly Cash Flow**")
        
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

        fig = go.Figure()
        fig.add_trace(go.Bar(name="Income", x=months, y=[58, 74, 82, 66, 83, 95], marker_color="#22c55e"))
        fig.add_trace(go.Bar(name="Expense", x=months, y=[38, 49, 63, 53, 55, 66], marker_color="#ef4444"))
        fig.update_layout(barmode="group", legend=dict(orientation="h", y=1.18, x=0.65))
        fig = apply_dark_plotly(fig)
        
        st.plotly_chart(fig, use_container_width=True)


def expense_breakdown_donut():
    """Render the YTD expense breakdown donut chart."""
    with st.container(border=True):
        st.markdown("**YTD Expense Breakdown**")
        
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
        
        st.plotly_chart(fig, use_container_width=True)


# =============================================================================
# EMPTY STATE & RESULT DISPLAY
# =============================================================================

def empty_state(icon, message):
    """Render a centred empty-state placeholder."""
    st.markdown(f"<div style='text-align:center;padding:40px;'><div style='font-size:3rem;'>{icon}</div><div style='color:#888;'>{message}</div></div>", unsafe_allow_html=True)


def result_display(title, value, badge_text="", badge_class="b-green"):
    """Render a centred result card."""
    with st.container(border=True):
        st.caption(title)
        st.markdown(f"### {value}")
        if badge_text:
            st.success(badge_text) if "green" in badge_class else st.warning(badge_text)


# =============================================================================
# PROGRESS BAR
# =============================================================================

def progress_bar(label, pct, color="green"):
    """Render a labelled progress bar."""
    st.write(label)
    st.progress(pct / 100)
    st.caption(f"{pct}%")


# =============================================================================
# NOTIFICATION ITEM
# =============================================================================

def notification_item(icon, title, message, time_str="", badge_text="", badge_kind="gray"):
    """Render a single notification row."""
    with st.container(border=True):
        col1, col2 = st.columns([1, 10])
        with col1:
            st.markdown(f"<div style='font-size:1.5rem;'>{icon}</div>", unsafe_allow_html=True)
        with col2:
            st.write(f"**{title}**")
            st.caption(message)
            if time_str:
                st.caption(f"🕐 {time_str}")