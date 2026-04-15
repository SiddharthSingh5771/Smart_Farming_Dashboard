# pages/about.py
# About Page - Project overview, tech stack, and ML model metrics

import streamlit as st
import plotly.graph_objects as go

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    section_title,
)

try:
    from config import (
        APP_NAME, VERSION,
        CROP_MODEL_ACCURACY, DISEASE_MODEL_ACCURACY,
        CROP_MODEL_CLASSES, DISEASE_MODEL_CLASSES,
        CROP_DATASET_SIZE, DISEASE_DATASET_SIZE,
    )
except ImportError:
    APP_NAME               = "Smart Farming Dashboard"
    VERSION                = "1.0"
    CROP_MODEL_ACCURACY    = 99.09
    DISEASE_MODEL_ACCURACY = 87.50
    CROP_MODEL_CLASSES     = 22
    DISEASE_MODEL_CLASSES  = 38
    CROP_DATASET_SIZE      = 2200
    DISEASE_DATASET_SIZE   = 43444


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def _accuracy_gauge(value: float, title: str, color: str) -> go.Figure:
    """
    Creates a gauge chart for displaying model accuracy.

    Args:
        value: Accuracy percentage (0-100).
        title: Chart title label.
        color: Hex color for the gauge bar.

    Returns:
        A Plotly Figure object.
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        number={
            "suffix"     : "%",
            "font"       : {"size": 36, "color": "#f8fafc"},
            "valueformat": ".2f",
        },
        title={
            "text": title,
            "font": {"size": 14, "color": COLOR_SCHEME["muted"]},
        },
        gauge={
            "axis": {
                "range"    : [0, 100],
                "tickcolor": COLOR_SCHEME["muted"],
                "tickwidth": 1,
                "tickvals" : [0, 25, 50, 75, 100],
            },
            "bar"        : {"color": color, "thickness": 0.28},
            "bgcolor"    : "rgba(255,255,255,0.03)",
            "borderwidth": 0,
            "steps"      : [
                {"range": [0,  60],  "color": "rgba(239,68,68,0.12)"},
                {"range": [60, 80],  "color": "rgba(245,158,11,0.12)"},
                {"range": [80, 100], "color": "rgba(34,197,94,0.12)"},
            ],
            "threshold": {
                "line"     : {"color": color, "width": 4},
                "thickness": 0.85,
                "value"    : value,
            },
        },
    ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor ="rgba(0,0,0,0)",
        margin       =dict(t=40, b=20, l=30, r=30),
        height       =240,
        font         ={"family": "Inter, sans-serif", "color": "#f8fafc"},
    )
    return fig


def _card_header(text: str, color: str = COLOR_SCHEME["green"]) -> None:
    """
    Renders a full-width title card that stretches across the column.
    Both columns will have equal-width cards automatically.

    Args:
        text : HTML string for the title (supports emoji HTML entities).
        color: Accent color for the left border and background tint.
    """
    st.markdown(
        f'<div style="'
        f'display:block;'
        f'width:100%;'
        f'box-sizing:border-box;'
        f'background:rgba(255,255,255,0.04);'
        f'border:1px solid {color}33;'
        f'border-left:4px solid {color};'
        f'border-radius:12px;'
        f'padding:10px 18px;'
        f'margin-bottom:16px;">'
        f'<span style="'
        f'font-size:0.95rem;'
        f'font-weight:700;'
        f'color:{COLOR_SCHEME["title"]};'
        f'white-space:nowrap;">'
        f'{text}'
        f'</span>'
        f'</div>',
        unsafe_allow_html=True,
    )


def _tech_badge(icon: str, name: str, purpose: str, color: str) -> str:
    """Returns HTML for a technology badge card."""
    return (
        f'<div style="background:rgba(255,255,255,0.04);'
        f'border:1px solid {color}40;'
        f'border-radius:14px;padding:14px 16px;'
        f'display:flex;align-items:center;'
        f'gap:12px;margin-bottom:10px;">'
        f'<div style="font-size:1.6rem;min-width:36px;'
        f'text-align:center;">{icon}</div>'
        f'<div>'
        f'<div style="font-weight:700;color:{COLOR_SCHEME["title"]};'
        f'font-size:0.95rem;">{name}</div>'
        f'<div style="color:{COLOR_SCHEME["muted"]};'
        f'font-size:0.78rem;">{purpose}</div>'
        f'</div>'
        f'<div style="margin-left:auto;">'
        f'<span style="background:{color}25;color:{color};'
        f'border:1px solid {color}40;'
        f'border-radius:8px;padding:3px 8px;'
        f'font-size:0.7rem;font-weight:600;">Active</span>'
        f'</div>'
        f'</div>'
    )


def _stat_pill(label: str, value: str) -> str:
    """Returns HTML for a small stat pill."""
    return (
        f'<div style="background:rgba(255,255,255,0.06);'
        f'border:1px solid {COLOR_SCHEME["border"]};'
        f'border-radius:12px;padding:10px 16px;'
        f'text-align:center;flex:1;">'
        f'<div style="font-size:1.4rem;font-weight:800;'
        f'color:{COLOR_SCHEME["title"]};">{value}</div>'
        f'<div style="font-size:0.72rem;color:{COLOR_SCHEME["muted"]};'
        f'margin-top:2px;">{label}</div>'
        f'</div>'
    )


def _table_row(label: str, value: str, first: bool = False) -> str:
    """Returns HTML for a dataset table row."""
    border = "" if first else f"border-top:1px solid {COLOR_SCHEME['border']};"
    return (
        f'<tr>'
        f'<td style="color:{COLOR_SCHEME["muted"]};'
        f'padding:8px 0;{border}">{label}</td>'
        f'<td style="color:{COLOR_SCHEME["title"]};'
        f'text-align:right;font-weight:600;{border}">{value}</td>'
        f'</tr>'
    )


# =============================================================================
# PAGE
# =============================================================================

def page_about():
    """
    About page: Displays project overview, ML model accuracy metrics,
    tech stack, dataset information, and system architecture.
    """

    # -------------------------------------------------------------------------
    # HEADER
    # -------------------------------------------------------------------------
    page_title("About", "Project Overview &amp; Model Intelligence")
    spacer(16)

    # -------------------------------------------------------------------------
    # PROJECT HERO CARD
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div class="card" style="'
        f'background:linear-gradient('
        f'135deg,rgba(22,101,52,0.3) 0%,rgba(15,23,42,0.4) 100%);'
        f'border:1px solid rgba(34,197,94,0.2);'
        f'padding:36px;text-align:center;">'

        f'<div style="font-size:3.5rem;margin-bottom:10px;">&#127807;</div>'

        f'<div style="font-size:1.8rem;font-weight:800;'
        f'color:{COLOR_SCHEME["title"]};margin-bottom:8px;">'
        f'{APP_NAME}</div>'

        f'<div style="font-size:1rem;color:{COLOR_SCHEME["muted"]};'
        f'max-width:600px;margin:0 auto 20px;">'
        f'An AI-powered precision agriculture platform combining real-time '
        f'weather intelligence, machine learning crop recommendations, and '
        f'deep learning plant disease detection.'
        f'</div>'

        f'<div style="display:flex;gap:10px;'
        f'justify-content:center;flex-wrap:wrap;">'
        f'<span class="badge b-green">v{VERSION}</span>'
        f'<span class="badge b-blue">Final Year Project</span>'
        f'<span class="badge b-amber">B.Tech CSE</span>'
        f'<span class="badge b-gray">'
        f'Python &middot; Streamlit &middot; TensorFlow</span>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    spacer(28)

    # -------------------------------------------------------------------------
    # SECTION: ML MODEL PERFORMANCE
    # -------------------------------------------------------------------------
    section_title("AI Model Performance", "&#129504;")

    col_crop, col_disease = st.columns(2, gap="large")

    # ── Crop Recommendation Model ──────────────────────────────────────────
    with col_crop:

        # Full-width title card — green accent
        _card_header(
            "&#127807; Crop Recommendation Model",
            color=COLOR_SCHEME["green"],
        )

        fig_crop = _accuracy_gauge(
            CROP_MODEL_ACCURACY,
            "Test Accuracy",
            COLOR_SCHEME["green"],
        )
        st.plotly_chart(
            fig_crop,
            use_container_width=True,
            key="gauge_crop",
        )

        # Stat pills
        st.markdown(
            '<div style="display:flex;gap:8px;margin-top:4px;">'
            + _stat_pill("Algorithm",        "Random Forest")
            + _stat_pill("Training Samples", f"{CROP_DATASET_SIZE:,}")
            + _stat_pill("Crop Classes",     str(CROP_MODEL_CLASSES))
            + '</div>',
            unsafe_allow_html=True,
        )

        spacer(14)

        # Info box
        st.markdown(
            f'<div style="background:rgba(34,197,94,0.07);'
            f'border-radius:10px;padding:12px 14px;margin-top:8px;">'
            f'<div style="font-size:0.78rem;'
            f'color:{COLOR_SCHEME["muted"]};line-height:1.7;">'
            f'<b style="color:{COLOR_SCHEME["title"]};">Input features:</b> '
            f'Nitrogen (N), Phosphorus (P), Potassium (K), '
            f'Temperature, Humidity, pH, Rainfall<br>'
            f'<b style="color:{COLOR_SCHEME["title"]};">Dataset:</b> '
            f'Crop Recommendation Dataset &middot; Kaggle'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    # ── Plant Disease Detection Model ─────────────────────────────────────
    with col_disease:

        # Full-width title card — amber accent
        _card_header(
            "&#129440; Plant Disease Detection Model",
            color=COLOR_SCHEME["amber"],
        )

        fig_disease = _accuracy_gauge(
            DISEASE_MODEL_ACCURACY,
            "Validation Accuracy",
            COLOR_SCHEME["amber"],
        )
        st.plotly_chart(
            fig_disease,
            use_container_width=True,
            key="gauge_disease",
        )

        # Stat pills
        st.markdown(
            '<div style="display:flex;gap:8px;margin-top:4px;">'
            + _stat_pill("Architecture",    "MobileNetV2")
            + _stat_pill("Training Images", f"{DISEASE_DATASET_SIZE:,}")
            + _stat_pill("Disease Classes", str(DISEASE_MODEL_CLASSES))
            + '</div>',
            unsafe_allow_html=True,
        )

        spacer(14)

        # Info box
        st.markdown(
            f'<div style="background:rgba(245,158,11,0.07);'
            f'border-radius:10px;padding:12px 14px;margin-top:8px;">'
            f'<div style="font-size:0.78rem;'
            f'color:{COLOR_SCHEME["muted"]};line-height:1.7;">'
            f'<b style="color:{COLOR_SCHEME["title"]};">Transfer Learning:</b> '
            f'MobileNetV2 pre-trained on ImageNet, '
            f'fine-tuned on PlantVillage<br>'
            f'<b style="color:{COLOR_SCHEME["title"]};">Supported plants:</b> '
            f'Apple, Corn, Grape, Tomato, Potato, Pepper, '
            f'Peach + 7 more species'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    spacer(28)

    # -------------------------------------------------------------------------
    # SECTION: TECH STACK
    # -------------------------------------------------------------------------
    section_title("Technology Stack", "&#9881;&#65039;")

    t1, t2, t3 = st.columns(3, gap="large")

    with t1:
        _card_header(
            "&#127912; Frontend &amp; Visualization",
            color=COLOR_SCHEME["blue"],
        )
        st.markdown(
            _tech_badge(
                "&#9889;", "Streamlit",
                "Web application framework",       "#3b82f6",
            )
            + _tech_badge(
                "&#128200;", "Plotly",
                "Interactive charts &amp; graphs", "#8b5cf6",
            )
            + _tech_badge(
                "&#127917;", "Bootstrap Icons",
                "Icon library v1.10.5",            "#64748b",
            )
            + _tech_badge(
                "&#128506;&#65039;", "Folium",
                "Interactive map visualizations",  "#22c55e",
            ),
            unsafe_allow_html=True,
        )

    with t2:
        _card_header(
            "&#129504; Machine Learning &amp; AI",
            color=COLOR_SCHEME["green"],
        )
        st.markdown(
            _tech_badge(
                "&#127794;", "scikit-learn",
                "RandomForest crop model",         "#22c55e",
            )
            + _tech_badge(
                "&#129504;", "TensorFlow / Keras",
                "MobileNetV2 disease detection",   "#f59e0b",
            )
            + _tech_badge(
                "&#128444;&#65039;", "Pillow (PIL)",
                "Image preprocessing pipeline",    "#ec4899",
            )
            + _tech_badge(
                "&#128290;", "NumPy / Pandas",
                "Data processing &amp; analysis",  "#3b82f6",
            ),
            unsafe_allow_html=True,
        )

    with t3:
        _card_header(
            "&#128268; APIs &amp; Infrastructure",
            color=COLOR_SCHEME["amber"],
        )
        st.markdown(
            _tech_badge(
                "&#127780;&#65039;", "OpenWeatherMap API",
                "Live weather + 5-day forecast",   "#f59e0b",
            )
            + _tech_badge(
                "&#128225;", "Requests",
                "HTTP client for API calls",        "#64748b",
            )
            + _tech_badge(
                "&#128205;", "Geopy",
                "Geolocation services",             "#22c55e",
            )
            + _tech_badge(
                "&#128272;", "python-dotenv",
                "Secure API key management",        "#ef4444",
            ),
            unsafe_allow_html=True,
        )

    spacer(28)

    # -------------------------------------------------------------------------
    # SECTION: DATASET OVERVIEW
    # -------------------------------------------------------------------------
    section_title("Datasets Used", "&#128230;")

    d1, d2 = st.columns(2, gap="large")

    with d1:

        # Full-width title card — green accent
        _card_header(
            "&#127807; Crop Recommendation Dataset",
            color=COLOR_SCHEME["green"],
        )

        st.markdown(
            f'<div class="card">'
            f'<table style="width:100%;border-collapse:collapse;'
            f'font-size:0.85rem;">'
            + _table_row("Source",           "Kaggle",                     first=True)
            + _table_row("Total Samples",    "2,200 records")
            + _table_row("Features",         "7 soil &amp; climate parameters")
            + _table_row("Crop Classes",     "22 crop types")
            + _table_row("Train/Test Split", "80% / 20%")
            + _table_row("Format",           "CSV")
            + f'</table>'
            f'</div>',
            unsafe_allow_html=True,
        )

    with d2:

        # Full-width title card — amber accent
        _card_header(
            "&#129440; PlantVillage Disease Dataset",
            color=COLOR_SCHEME["amber"],
        )

        st.markdown(
            f'<div class="card">'
            f'<table style="width:100%;border-collapse:collapse;'
            f'font-size:0.85rem;">'
            + _table_row("Source",          "Penn State University",       first=True)
            + _table_row("Total Images",    "43,444 leaf images")
            + _table_row("Disease Classes", "38 categories")
            + _table_row("Plant Species",   "14 species")
            + _table_row("Image Size",      "224 \u00d7 224 pixels")
            + _table_row("Format",          "JPG / PNG")
            + f'</table>'
            f'</div>',
            unsafe_allow_html=True,
        )

    spacer(28)

    # -------------------------------------------------------------------------
    # SECTION: SYSTEM ARCHITECTURE
    # -------------------------------------------------------------------------
    section_title("System Architecture", "&#127959;&#65039;")

    arch_nodes = [
        (
            "&#127760;",
            "Data Sources",
            "Weather API · Farm Sensors",
            "59,130,246",
        ),
        (
            "&#9881;&#65039;",
            "Processing Layer",
            "Python · Pandas · NumPy",
            "245,158,11",
        ),
        (
            "&#129504;",
            "AI / ML Engine",
            "scikit-learn · TensorFlow",
            "34,197,94",
        ),
        (
            "&#128202;",
            "Dashboard UI",
            "Streamlit · Plotly",
            "139,92,246",
        ),
        (
            "&#128247;",
            "End User",
            "Farmer · Agronomist",
            "16,185,129",
        ),
    ]

    nodes_html = ""
    for i, (icon, label, subtitle, rgb) in enumerate(arch_nodes):
        nodes_html += (
            f'<div style="'
            f'background:rgba({rgb},0.15);'
            f'border:1px solid rgba({rgb},0.3);'
            f'border-radius:14px;'
            f'padding:16px 20px;'
            f'text-align:center;'
            f'min-width:130px;">'
            f'<div style="font-size:1.6rem;">{icon}</div>'
            f'<div style="font-weight:700;'
            f'color:{COLOR_SCHEME["title"]};'
            f'font-size:0.85rem;margin-top:6px;">{label}</div>'
            f'<div style="color:{COLOR_SCHEME["muted"]};'
            f'font-size:0.72rem;margin-top:4px;">{subtitle}</div>'
            f'</div>'
        )
        if i < len(arch_nodes) - 1:
            nodes_html += (
                f'<div style="font-size:1.4rem;'
                f'color:{COLOR_SCHEME["muted"]};'
                f'margin:0 6px;'
                f'display:flex;align-items:center;">&#8594;</div>'
            )

    st.markdown(
        f'<div class="card">'
        f'<div style="overflow-x:auto;padding:10px 0;">'
        f'<div style="display:flex;align-items:center;'
        f'justify-content:center;flex-wrap:wrap;'
        f'gap:6px;min-width:fit-content;margin:0 auto;">'
        f'{nodes_html}'
        f'</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    spacer(28)

    # -------------------------------------------------------------------------
    # FOOTER / ACKNOWLEDGEMENTS
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div class="card" style="text-align:center;padding:28px;">'
        f'<div style="font-size:0.85rem;'
        f'color:{COLOR_SCHEME["muted"]};line-height:1.8;">'

        f'<b style="color:{COLOR_SCHEME["title"]};">Datasets:</b> '
        f'PlantVillage (Penn State University available on Kaggle) '
        f'&nbsp;&middot;&nbsp; '
        f'Crop Recommendation (Kaggle / Atharva Ingle)<br>'

        f'<b style="color:{COLOR_SCHEME["title"]};">Weather Data:</b> '
        f'OpenWeatherMap API (Free Tier)<br>'

        f'<b style="color:{COLOR_SCHEME["title"]};">Framework:</b> '
        f'Built entirely in Python &middot; Streamlit '
        f'&middot; TensorFlow &middot; scikit-learn<br><br>'

        f'<span style="font-size:0.78rem;color:{COLOR_SCHEME["border"]};">'
        f'{APP_NAME} v{VERSION} &nbsp;&middot;&nbsp; '
        f'Final Year B.Tech Project &nbsp;&middot;&nbsp; '
        f'Computer Science &amp; Engineering'
        f'</span>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )