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
    page_about,
)

# =============================================================================
# WEATHER SERVICE AND CONFIGURATION
# =============================================================================
from weather_service import (
    WeatherService,
    INDIAN_CITIES
)

import logging
import io
import csv

try:
    from config import DEFAULT_CITY, APP_NAME, VERSION
except ImportError:
    DEFAULT_CITY = "Udaipur"
    APP_NAME = "Smart Farming Dashboard"
    VERSION = "1.0"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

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

    /* Proportional Column & Card Alignment */
    div[data-testid="stHorizontalBlock"] {{
        display: flex;
        align-items: stretch !important;
    }}

    div[data-testid="column"] {{
        display: flex;
        flex-direction: column;
        flex: 1 1 0%;
    }}

    /* Target the vertical block inside columns to grow */
    div[data-testid="column"] > div[data-testid="stVerticalBlock"] {{
        flex-grow: 1;
        display: flex;
        flex-direction: column;
        height: 100% !important;
    }}

    /* Ensure cards inside columns occupy full height */
    .card {{
        background: rgba(30, 41, 59, 0.4);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 20px;
        padding: 18px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        display: flex;
        flex-direction: column;
        height: 100% !important;
        flex-grow: 1;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        animation: fadeIn 0.5s ease-out forwards;
    }}

    /* Target Streamlit's native container with border=True to behave like our cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        height: 100% !important;
        display: flex;
        flex-direction: column;
    }}

    div[data-testid="stVerticalBlockBorderWrapper"] > div {{
        flex-grow: 1;
    }}

    .card:hover {{
        transform: translateY(-5px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.2);
        border-color: rgba(255,255,255,0.2);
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
# CACHED RESOURCES
# =============================================================================

@st.cache_resource
def get_weather_service():
    """Creates and returns a cached WeatherService instance."""
    return WeatherService()


# =============================================================================
# TOP HEADER COMPONENT
# =============================================================================

def _generate_farm_report_csv() -> bytes:
    """
    Generates a CSV summary report of current farm data.

    Returns:
        CSV content as bytes, ready for Streamlit download button.
    """
    import datetime
    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow(["Smart Farming Dashboard — Farm Summary Report"])
    writer.writerow(["Generated on", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
    writer.writerow([])

    writer.writerow(["=== FARM OVERVIEW ==="])
    writer.writerow(["Metric", "Value", "Change"])
    writer.writerow(["Field Health", "92%", "Optimal"])
    writer.writerow(["Total Yield (YTD)", "12,450 tons", "+8% vs last year"])
    writer.writerow(["Total Cultivated Area", "450 hectares", "+12%"])
    writer.writerow(["Active Crops", "12 types", "Diverse portfolio"])
    writer.writerow(["Harvest In Progress", "3 fields", "On schedule"])
    writer.writerow(["Soil Health Score", "7.8 / 10", "Good"])
    writer.writerow([])

    writer.writerow(["=== FINANCIAL SUMMARY ==="])
    writer.writerow(["Metric", "Value", "Change"])
    writer.writerow(["Total Revenue (YTD)", "$145,250", "+12%"])
    writer.writerow(["Total Expenses (YTD)", "$82,400", "+5%"])
    writer.writerow(["Net Profit Margin", "43.2%", ""])
    writer.writerow(["Accounts Receivable", "$12,500", ""])
    writer.writerow([])

    writer.writerow(["=== LIVESTOCK ==="])
    writer.writerow(["Category", "Count", "Status"])
    writer.writerow(["Cattle", 245, "Healthy"])
    writer.writerow(["Sheep", 320, "Healthy"])
    writer.writerow(["Poultry", 85, "Healthy"])
    writer.writerow(["Total Animals", 650, ""])
    writer.writerow([])

    writer.writerow(["=== EQUIPMENT STATUS ==="])
    writer.writerow(["Equipment", "Fuel Level", "Status"])
    writer.writerow(["Tractor - John Deere", "85%", "Active"])
    writer.writerow(["Harvester - Case IH", "72%", "Active"])
    writer.writerow(["Irrigation Pump #1", "45%", "Maintenance"])
    writer.writerow(["Sprayer - Hardi", "90%", "Active"])
    writer.writerow(["Tractor - Kubota", "15%", "Service Due"])

    return output.getvalue().encode("utf-8")


def top_header():
    """Renders the top navigation header with search, date filters, export, and user profile."""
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
        st.download_button(
            label="Download Report 📥",
            data=_generate_farm_report_csv(),
            file_name="smart_farming_report.csv",
            mime="text/csv",
            use_container_width=True,
        )

    with c5:
        st.markdown(
            f"""
            <div style="display:flex; align-items:center; gap:10px; justify-content:flex-end;">
                <div style="text-align:right;">
                    <div style="font-weight:700; color:{COLOR_SCHEME["title"]}; font-size:0.9rem;">Farm Manager</div>
                    <div style="font-size:0.7rem; color:{COLOR_SCHEME["muted"]};">Administrator</div>
                </div>
                <div style="width:34px; height:34px; background:linear-gradient(135deg, #22c55e, #16a34a);
                            border-radius:50%; display:flex; align-items:center; justify-content:center;
                            font-weight:600; color:white; font-size:0.8rem;">FM</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# =============================================================================
# SIDEBAR NAVIGATION
# =============================================================================

@st.cache_data
def get_base64_logo():
    """Reads and encodes the logo image for efficient rendering."""
    try:
        with open("logo.png", "rb") as f:
            return __import__("base64").b64encode(f.read()).decode()
    except FileNotFoundError:
        return None

with st.sidebar:
    # Logo
    logo_b64 = get_base64_logo()
    if logo_b64:
        st.markdown(
            f"""
            <div style="text-align:center; margin-top:-45px; margin-bottom:-12px;">
                <img src="data:image/png;base64,{logo_b64}" style="width:100%; max-width:260px;">
            </div>
            """,
            unsafe_allow_html=True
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
            "Finance",
            "Plantation",
            "Livestock",
            "Reports",
            "Workers",
            "Equipments",
            "Messages",
            "Notifications",
            "About",
        ],
        icons=[
            "grid",
            "cash",
            "tree",
            "heart-pulse",
            "file-earmark-text",
            "people",
            "tools",
            "chat-left-text",
            "bell",
            "info-circle",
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

# Page routing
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

# Execute selected page
if page in PAGE_FUNCTIONS:
    PAGE_FUNCTIONS[page]()