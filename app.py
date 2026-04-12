# app.py
# Smart Farming Dashboard - Real-Time Weather Integration
#
# Setup Instructions:
#   1. Configure your API key in config.py
#   2. Execute: streamlit run app.py

import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

import streamlit as st
from streamlit_option_menu import option_menu

# =============================================================================
# IMPORT COMPONENTS
# =============================================================================
from components import (
    COLOR_SCHEME,
    spacer
)

# =============================================================================
# IMPORT ALL PAGES
# =============================================================================
from pages import (
    page_dashboard,
    page_finance,
    page_plantation,
    page_livestock,
    page_reports,
    page_workers,
    page_equipments,
    page_messages,
    page_notifications,
    page_about
)

# =============================================================================
# WEATHER SERVICE AND CONFIGURATION
# =============================================================================
from weather_service import (
    INDIAN_CITIES,
    get_weather_service,
)

try:
    from config import DEFAULT_CITY
except ImportError:
    DEFAULT_CITY = "Udaipur"

# =============================================================================
# PAGE CONFIGURATION
# =============================================================================
st.set_page_config(
    page_title="Smart Farming Dashboard",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================================================
# CUSTOM CSS STYLING
# =============================================================================
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    @import url("https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.5/font/bootstrap-icons.css");

    html, body, [data-testid="stAppViewContainer"], [data-testid="stSidebar"] {{
        font-family: 'Inter', sans-serif;
    }}

    input, select, textarea, button {{
        font-family: 'Inter', sans-serif;
    }}

    header[data-testid="stHeader"] {{
        background: transparent;
    }}

    footer {{
        visibility: hidden;
    }}

    .stDeployButton {{
        display: none;
    }}

    div[data-testid="stDecoration"] {{
        visibility: hidden;
        height: 0px;
        display: none;
    }}

    [data-testid="stAppViewContainer"] {{
        background: radial-gradient(120% 120% at 50% 10%, {COLOR_SCHEME["bg1"]} 0%, {COLOR_SCHEME["bg0"]} 50%, #000000 100%);
        color: {COLOR_SCHEME["text"]};
    }}

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1400px;
    }}

    section[data-testid="stSidebar"] {{
        background: transparent !important;
        border-right: 1px solid {COLOR_SCHEME["border"]};
    }}

    section[data-testid="stSidebar"] > div {{
        background: transparent !important;
    }}

    section[data-testid="stSidebar"] * {{
        color: {COLOR_SCHEME["text"]};
    }}

    [data-testid="stSidebarContent"] {{
        background: transparent !important;
    }}

    /* Hide default Streamlit sidebar navigation */
    [data-testid="stSidebarNav"] {{
        display: none !important;
    }}

    ::-webkit-scrollbar {{
        width: 8px;
        height: 8px;
    }}

    ::-webkit-scrollbar-track {{
        background: {COLOR_SCHEME["bg0"]};
    }}

    ::-webkit-scrollbar-thumb {{
        background: {COLOR_SCHEME["border"]};
        border-radius: 4px;
    }}

    .stTextInput input, .stDateInput input, .stSelectbox select, .stNumberInput input {{
        background: rgba(255,255,255,0.03) !important;
        color: {COLOR_SCHEME["text"]} !important;
        border: 1px solid {COLOR_SCHEME["border"]} !important;
        border-radius: 12px !important;
        height: 42px !important;
    }}

    .stButton>button, .stDownloadButton>button {{
        background: linear-gradient(135deg, #166534 0%, #15803d 100%) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        color: #f0fdf4 !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        height: 42px !important;
    }}

    .stButton>button:hover {{
        background: linear-gradient(135deg, #15803d 0%, #16a34a 100%) !important;
        transform: translateY(-2px);
    }}

    .card {{
        background: rgba(30, 41, 59, 0.4);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 20px;
        padding: 18px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        height: auto !important;
        min-height: 0 !important;
        display: inline-block;
        width: 100%;
        align-self: flex-start !important;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        animation: fadeIn 0.5s ease-out forwards;
    }}

    .card:hover {{
        transform: translateY(-5px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.2);
        border-color: rgba(255,255,255,0.2);
    }}

    div[data-testid="column"] > div {{
        height: auto !important;
        align-self: flex-start !important;
    }}

    .card-title {{
        font-weight: 700;
        color: {COLOR_SCHEME["title"]};
        font-size: 1.1rem;
        margin-bottom: 12px;
    }}

    .section-title {{
        font-size: 1.2rem;
        font-weight: 700;
        color: {COLOR_SCHEME["title"]};
        margin: 20px 0 14px 0;
    }}

    .card-header {{
        font-size: 1rem;
        font-weight: 600;
        color: {COLOR_SCHEME["title"]};
        margin-bottom: 12px;
        padding-bottom: 10px;
        border-bottom: 1px solid {COLOR_SCHEME["border"]};
    }}

    .kpi {{
        font-size: 2.25rem;
        font-weight: 800;
        color: {COLOR_SCHEME["title"]};
        line-height: 1.2;
    }}

    .sub {{
        font-size: 0.875rem;
        color: {COLOR_SCHEME["muted"]};
        margin-top: 4px;
    }}

    .badge {{
        display: inline-flex;
        align-items: center;
        padding: 4px 12px;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        border: 1px solid rgba(255,255,255,0.1);
        text-transform: uppercase;
    }}

    .b-green {{ background: rgba(34,197,94,0.15); color: #86efac; border-color: rgba(34,197,94,0.2); }}
    .b-red {{ background: rgba(239,68,68,0.15); color: #fca5a5; border-color: rgba(239,68,68,0.2); }}
    .b-amber {{ background: rgba(245,158,11,0.15); color: #fcd34d; border-color: rgba(245,158,11,0.2); }}
    .b-gray {{ background: rgba(148,163,184,0.15); color: #e2e8f0; border-color: rgba(148,163,184,0.2); }}
    .b-blue {{ background: rgba(59,130,246,0.15); color: #93c5fd; border-color: rgba(59,130,246,0.2); }}

    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
        background-color: transparent;
        border-bottom: 1px solid {COLOR_SCHEME["border"]};
    }}

    .stTabs [data-baseweb="tab"] {{
        height: 50px;
        background-color: transparent;
        border: none;
        color: {COLOR_SCHEME["muted"]};
        font-weight: 600;
    }}

    .stTabs [aria-selected="true"] {{
        color: {COLOR_SCHEME["green"]} !important;
        border-bottom: 2px solid {COLOR_SCHEME["green"]} !important;
    }}

    .live-indicator {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 4px 10px;
        background: rgba(34,197,94,0.15);
        border-radius: 20px;
        font-size: 0.75rem;
        color: #86efac;
    }}

    .live-dot {{
        width: 8px;
        height: 8px;
        background: #22c55e;
        border-radius: 50%;
        animation: pulse 2s infinite;
    }}

    @keyframes pulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.5; }}
    }}

    @keyframes fadeIn {{
        from {{ opacity: 0; transform: translateY(10px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# =============================================================================
# TOP HEADER COMPONENT
# =============================================================================

def top_header():
    """Renders the top navigation header."""
    c1, c2, c3, c4, c5 = st.columns(
        [2.5, 1.2, 1.2, 1.3, 1.5],
        gap="small",
        vertical_alignment="center"
    )

    with c1:
        st.text_input("Search", placeholder="🔍 Search here...", label_visibility="collapsed")

    with c2:
        st.date_input("From Date", value=None, format="DD/MM/YYYY", label_visibility="collapsed")

    with c3:
        st.date_input("To Date", value=None, format="DD/MM/YYYY", label_visibility="collapsed")

    with c4:
        from datetime import datetime as _dt
        _city    = st.session_state.get("farm_city", DEFAULT_CITY)
        _crop    = st.session_state.get("crop_result", "N/A")
        _h_count = len(st.session_state.get("health_log", []))
        _t_count = len(st.session_state.get("assigned_tasks", []))
        _m_count = len(st.session_state.get("maintenance_log", []))
        _summary = (
            "Module,Metric,Value\n"
            f"General,Report Generated,{_dt.now().strftime('%Y-%m-%d %H:%M')}\n"
            f"General,Farm Location,{_city}\n"
            "Farm Overview,Field Health,92% Optimal\n"
            "Finance,Net Profit Margin,43.2%\n"
            "Finance,Revenue YTD,₹1.21 Cr\n"
            "Plantation,Cultivated Area,450 Hectares\n"
            f"Plantation,Last AI Crop Recommendation,{_crop}\n"
            "Livestock,Total Animals,650\n"
            f"Livestock,Health Incidents Logged (session),{_h_count}\n"
            "Workers,Active Workers,45\n"
            f"Workers,Tasks Assigned (session),{_t_count}\n"
            "Equipment,Operational Units,13 of 18\n"
            f"Equipment,Maintenance Logs (session),{_m_count}\n"
        )
        st.download_button(
            "Download Report \U0001f4e5",
            data=_summary,
            file_name=f"smart_farming_{_dt.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True
        )

    with c5:
        st.markdown(
            f"""
            <div style="display:flex; align-items:center; gap:10px; justify-content:flex-end;">
                <div style="text-align:right;">
                    <div style="font-weight:700; color:{COLOR_SCHEME["title"]}; font-size:0.9rem;">Rajesh Patel</div>
                    <div style="font-size:0.7rem; color:{COLOR_SCHEME["muted"]};">Farm Owner</div>
                </div>
                <div style="width:34px; height:34px; background:linear-gradient(135deg, #22c55e, #16a34a);
                            border-radius:50%; display:flex; align-items:center; justify-content:center;
                            font-weight:600; color:white; font-size:0.8rem;">RP</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# =============================================================================
# SIDEBAR NAVIGATION
# =============================================================================

@st.cache_data
def _get_logo_b64():
    """Read and base64-encode the logo once; cached for the lifetime of the process."""
    try:
        import base64
        with open("logo.png", "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return None


with st.sidebar:
    # Logo
    _logo = _get_logo_b64()
    if _logo:
        st.markdown(
            f'<div style="text-align:center; margin-top:-45px; margin-bottom:-12px;">'
            f'<img src="data:image/png;base64,{_logo}" style="width:100%; max-width:260px;">'
            f'</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div style="text-align:center; padding:20px 0; margin-bottom:10px;">
                <div style="font-size:2.5rem;">🌿</div>
                <div style="font-size:1.2rem; font-weight:700; color:{COLOR_SCHEME['green']};">Smart Farm</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Location selection
    st.markdown("### 📍 Farm Location")

    if 'farm_city' not in st.session_state:
        st.session_state['farm_city'] = DEFAULT_CITY

    selected_city = st.selectbox(
        "Select Location",
        options=list(INDIAN_CITIES.keys()),
        index=list(INDIAN_CITIES.keys()).index(st.session_state['farm_city']),
        label_visibility="collapsed"
    )

    if selected_city != st.session_state['farm_city']:
        st.session_state['farm_city'] = selected_city
        st.rerun()

    st.markdown("---")

    # Navigation menu
    page = option_menu(
        None,
        [
            "Dashboard",
            "Plantation",
            "Finance",
            "Livestock",
            "Reports",
            "Workers",
            "Equipments",
            "Messages",
            "Notifications",
            "About"
        ],
        icons=[
            "grid",
            "tree",
            "cash",
            "heart-pulse",
            "file-earmark-text",
            "people",
            "tools",
            "chat-left-text",
            "bell",
            "info-circle"
        ],
        default_index=0,
        styles={
            "container": {"padding": "0", "background-color": "transparent"},
            "icon": {"color": COLOR_SCHEME["text"], "font-size": "18px"},
            "nav-link": {
                "font-size": "15px",
                "text-align": "left",
                "margin": "6px 0",
                "border-radius": "12px"
            },
            "nav-link-selected": {"background-color": "#166534"},
        },
    )

    st.markdown("---")

    # Weather API status
    weather_service = get_weather_service()

    if weather_service.is_configured():
        st.markdown(
            f"""
            <div style="padding: 10px; background: rgba(34,197,94,0.1); border-radius: 10px; text-align: center;">
                <span class="live-indicator"><span class="live-dot"></span> Weather API Active</span>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <div style="padding: 10px; background: rgba(239,68,68,0.1); border-radius: 10px; text-align: center;">
                <span style="color: {COLOR_SCHEME['red']}; font-size: 0.8rem;">⚠️ Configure API in config.py</span>
            </div>
            """,
            unsafe_allow_html=True
        )


# =============================================================================
# MAIN APP EXECUTION
# =============================================================================

# Top header
top_header()
spacer(10)



# Execute selected page
PAGE_FUNCTIONS = {
    "Dashboard": page_dashboard,
    "Finance": page_finance,
    "Plantation": page_plantation,
    "Livestock": page_livestock,
    "Reports": page_reports,
    "Workers": page_workers,
    "Equipments": page_equipments,
    "Messages": page_messages,
    "Notifications": page_notifications,
    "About": page_about,
}

if page in PAGE_FUNCTIONS:
    PAGE_FUNCTIONS[page]()