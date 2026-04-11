# pages/about.py
# About Page - Project overview, tech stack, and ML model metrics

import streamlit as st
import plotly.graph_objects as go

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
)

try:
    from config import (
        APP_NAME, VERSION,
        CROP_MODEL_ACCURACY, DISEASE_MODEL_ACCURACY,
        CROP_MODEL_CLASSES, DISEASE_MODEL_CLASSES,
        CROP_DATASET_SIZE, DISEASE_DATASET_SIZE,
    )
except ImportError:
    APP_NAME = "Smart Farming Dashboard"
    VERSION = "1.0"
    CROP_MODEL_ACCURACY = 99.09
    DISEASE_MODEL_ACCURACY = 87.50
    CROP_MODEL_CLASSES = 22
    DISEASE_MODEL_CLASSES = 38
    CROP_DATASET_SIZE = 2200
    DISEASE_DATASET_SIZE = 43444


def _accuracy_gauge(value: float, title: str, color: str) -> go.Figure:
    """
    Creates a gauge chart for displaying model accuracy.

    Args:
        value: Accuracy percentage (0–100).
        title: Chart title label.
        color: Hex color for the gauge bar.

    Returns:
        A Plotly Figure object.
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        number={"suffix": "%", "font": {"size": 32, "color": "#f8fafc"}},
        title={"text": title, "font": {"size": 14, "color": COLOR_SCHEME["muted"]}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": COLOR_SCHEME["muted"], "tickwidth": 1},
            "bar": {"color": color, "thickness": 0.25},
            "bgcolor": "rgba(255,255,255,0.05)",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 60],  "color": "rgba(239,68,68,0.1)"},
                {"range": [60, 80], "color": "rgba(245,158,11,0.1)"},
                {"range": [80, 100],"color": "rgba(34,197,94,0.1)"},
            ],
            "threshold": {
                "line": {"color": color, "width": 3},
                "thickness": 0.8,
                "value": value,
            },
        },
    ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=30, b=10, l=20, r=20),
        height=220,
        font={"family": "Inter, sans-serif"},
    )
    return fig


def _tech_badge(icon: str, name: str, purpose: str, color: str) -> str:
    """Returns HTML for a technology badge card."""
    return f"""
    <div style="
        background: rgba(255,255,255,0.04);
        border: 1px solid {color}40;
        border-radius: 14px;
        padding: 14px 16px;
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 10px;
        transition: all 0.2s;
    ">
        <div style="font-size: 1.6rem; min-width: 36px; text-align: center;">{icon}</div>
        <div>
            <div style="font-weight: 700; color: {COLOR_SCHEME['title']}; font-size: 0.95rem;">{name}</div>
            <div style="color: {COLOR_SCHEME['muted']}; font-size: 0.78rem;">{purpose}</div>
        </div>
        <div style="margin-left: auto;">
            <span style="
                background: {color}25;
                color: {color};
                border: 1px solid {color}40;
                border-radius: 8px;
                padding: 3px 8px;
                font-size: 0.7rem;
                font-weight: 600;
            ">Active</span>
        </div>
    </div>
    """


def _stat_pill(label: str, value: str) -> str:
    """Returns HTML for a small stat pill."""
    return f"""
    <div style="
        background: rgba(255,255,255,0.06);
        border: 1px solid {COLOR_SCHEME['border']};
        border-radius: 12px;
        padding: 10px 16px;
        text-align: center;
        flex: 1;
    ">
        <div style="font-size: 1.4rem; font-weight: 800; color: {COLOR_SCHEME['title']};">{value}</div>
        <div style="font-size: 0.72rem; color: {COLOR_SCHEME['muted']}; margin-top: 2px;">{label}</div>
    </div>
    """


def page_about():
    """
    About page: Displays project overview, ML model accuracy metrics,
    tech stack, dataset information, and team details.
    """

    # -------------------------------------------------------------------------
    # HEADER
    # -------------------------------------------------------------------------
    page_title("About", "Project Overview & Model Intelligence")
    spacer(16)

    # -------------------------------------------------------------------------
    # PROJECT HERO CARD
    # -------------------------------------------------------------------------
    st.markdown(
        f"""
        <div class="card" style="
            background: linear-gradient(135deg, rgba(22,101,52,0.3) 0%, rgba(15,23,42,0.4) 100%);
            border: 1px solid rgba(34,197,94,0.2);
            padding: 36px;
            text-align: center;
        ">
            <div style="font-size: 3.5rem; margin-bottom: 10px;">🌿</div>
            <div style="font-size: 1.8rem; font-weight: 800; color: {COLOR_SCHEME['title']}; margin-bottom: 8px;">
                {APP_NAME}
            </div>
            <div style="font-size: 1rem; color: {COLOR_SCHEME['muted']}; max-width: 600px; margin: 0 auto 20px;">
                An AI-powered precision agriculture platform combining real-time weather intelligence,
                machine learning crop recommendations, and deep learning plant disease detection.
            </div>
            <div style="display: flex; gap: 10px; justify-content: center; flex-wrap: wrap;">
                <span class="badge b-green">v{VERSION}</span>
                <span class="badge b-blue">Final Year Project</span>
                <span class="badge b-amber">B.Tech CSE</span>
                <span class="badge b-gray">Python · Streamlit · TensorFlow</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    spacer(28)

    # -------------------------------------------------------------------------
    # SECTION: ML MODEL PERFORMANCE
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div class="section-title">🧠 AI Model Performance</div>',
        unsafe_allow_html=True,
    )

    col_crop, col_disease = st.columns(2, gap="large")

    # --- Crop Model ---
    with col_crop:
        st.markdown(
            '<div class="card" style="margin-bottom:4px;">'
            '<div class="card-header">🌱 Crop Recommendation Model</div></div>',
            unsafe_allow_html=True,
        )
        fig_crop = _accuracy_gauge(CROP_MODEL_ACCURACY, "Test Accuracy", COLOR_SCHEME["green"])
        st.plotly_chart(fig_crop, use_container_width=True, config={"displayModeBar": False})

        # Stat pills row
        st.markdown(
            f"""
            <div style="display: flex; gap: 8px; margin-top: 4px;">
                {_stat_pill("Algorithm", "Random Forest")}
                {_stat_pill("Training Samples", f"{CROP_DATASET_SIZE:,}")}
                {_stat_pill("Crop Classes", str(CROP_MODEL_CLASSES))}
            </div>
            """,
            unsafe_allow_html=True,
        )

        spacer(14)
        st.markdown(
            f"""
            <div style="background: rgba(34,197,94,0.07); border-radius: 10px; padding: 12px 14px; margin-top:8px;">
                <div style="font-size: 0.78rem; color: {COLOR_SCHEME['muted']}; line-height: 1.6;">
                    <b style="color:{COLOR_SCHEME['title']};">Input features:</b>
                    Nitrogen (N), Phosphorus (P), Potassium (K), Temperature, Humidity, pH, Rainfall<br>
                    <b style="color:{COLOR_SCHEME['title']};">Dataset:</b>
                    Crop Recommendation Dataset · Kaggle
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # --- Disease Model ---
    with col_disease:
        st.markdown(
            '<div class="card" style="margin-bottom:4px;">'
            '<div class="card-header">🦠 Plant Disease Detection Model</div></div>',
            unsafe_allow_html=True,
        )
        fig_disease = _accuracy_gauge(DISEASE_MODEL_ACCURACY, "Validation Accuracy", COLOR_SCHEME["amber"])
        st.plotly_chart(fig_disease, use_container_width=True, config={"displayModeBar": False})

        st.markdown(
            f"""
            <div style="display: flex; gap: 8px; margin-top: 4px;">
                {_stat_pill("Architecture", "MobileNetV2")}
                {_stat_pill("Training Images", f"{DISEASE_DATASET_SIZE:,}")}
                {_stat_pill("Disease Classes", str(DISEASE_MODEL_CLASSES))}
            </div>
            """,
            unsafe_allow_html=True,
        )

        spacer(14)
        st.markdown(
            f"""
            <div style="background: rgba(245,158,11,0.07); border-radius: 10px; padding: 12px 14px; margin-top:8px;">
                <div style="font-size: 0.78rem; color: {COLOR_SCHEME['muted']}; line-height: 1.6;">
                    <b style="color:{COLOR_SCHEME['title']};">Transfer Learning:</b>
                    MobileNetV2 pre-trained on ImageNet, fine-tuned on PlantVillage<br>
                    <b style="color:{COLOR_SCHEME['title']};">Supported plants:</b>
                    Apple, Corn, Grape, Tomato, Potato, Pepper, Peach + 7 more species
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    spacer(28)

    # -------------------------------------------------------------------------
    # SECTION: TECH STACK
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div class="section-title">⚙️ Technology Stack</div>',
        unsafe_allow_html=True,
    )

    t1, t2, t3 = st.columns(3, gap="large")

    with t1:
        st.markdown(
            '<div class="card" style="margin-bottom:4px;">'
            '<div class="card-header">🎨 Frontend & Visualization</div></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            _tech_badge("⚡", "Streamlit", "Web application framework", "#3b82f6") +
            _tech_badge("📈", "Plotly", "Interactive charts & graphs", "#8b5cf6") +
            _tech_badge("🎭", "Bootstrap Icons", "Icon library v1.10.5", "#64748b") +
            _tech_badge("🗺️", "Folium", "Interactive map visualizations", "#22c55e"),
            unsafe_allow_html=True,
        )

    with t2:
        st.markdown(
            '<div class="card" style="margin-bottom:4px;">'
            '<div class="card-header">🤖 Machine Learning & AI</div></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            _tech_badge("🌲", "scikit-learn", "RandomForest crop model", "#22c55e") +
            _tech_badge("🧠", "TensorFlow / Keras", "MobileNetV2 disease detection", "#f59e0b") +
            _tech_badge("🖼️", "Pillow (PIL)", "Image preprocessing pipeline", "#ec4899") +
            _tech_badge("🔢", "NumPy / Pandas", "Data processing & analysis", "#3b82f6"),
            unsafe_allow_html=True,
        )

    with t3:
        st.markdown(
            '<div class="card" style="margin-bottom:4px;">'
            '<div class="card-header">🔌 APIs & Infrastructure</div></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            _tech_badge("🌤️", "OpenWeatherMap API", "Live weather + 5-day forecast", "#f59e0b") +
            _tech_badge("📡", "Requests", "HTTP client for API calls", "#64748b") +
            _tech_badge("📍", "Geopy", "Geolocation services", "#22c55e") +
            _tech_badge("🔐", "python-dotenv", "Secure API key management", "#ef4444"),
            unsafe_allow_html=True,
        )

    spacer(28)

    # -------------------------------------------------------------------------
    # SECTION: DATASET OVERVIEW
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div class="section-title">📦 Datasets Used</div>',
        unsafe_allow_html=True,
    )

    d1, d2 = st.columns(2, gap="large")

    with d1:
        st.markdown(
            f"""
            <div class="card">
                <div class="card-header">🌱 Crop Recommendation Dataset</div>
                <table style="width:100%; border-collapse:collapse; font-size: 0.85rem;">
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0;">Source</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right;">Kaggle</td>
                    </tr>
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0; border-top:1px solid {COLOR_SCHEME['border']};">Total Samples</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right; border-top:1px solid {COLOR_SCHEME['border']};">2,200 records</td>
                    </tr>
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0; border-top:1px solid {COLOR_SCHEME['border']};">Features</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right; border-top:1px solid {COLOR_SCHEME['border']};">7 soil & climate parameters</td>
                    </tr>
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0; border-top:1px solid {COLOR_SCHEME['border']};">Crop Classes</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right; border-top:1px solid {COLOR_SCHEME['border']};">22 crop types</td>
                    </tr>
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0; border-top:1px solid {COLOR_SCHEME['border']};">Train / Test Split</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right; border-top:1px solid {COLOR_SCHEME['border']};">80% / 20%</td>
                    </tr>
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0; border-top:1px solid {COLOR_SCHEME['border']};">Format</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right; border-top:1px solid {COLOR_SCHEME['border']};">CSV</td>
                    </tr>
                </table>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with d2:
        st.markdown(
            f"""
            <div class="card">
                <div class="card-header">🦠 PlantVillage Disease Dataset</div>
                <table style="width:100%; border-collapse:collapse; font-size: 0.85rem;">
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0;">Source</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right;">Penn State University</td>
                    </tr>
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0; border-top:1px solid {COLOR_SCHEME['border']};">Total Images</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right; border-top:1px solid {COLOR_SCHEME['border']};">43,444 leaf images</td>
                    </tr>
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0; border-top:1px solid {COLOR_SCHEME['border']};">Disease Classes</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right; border-top:1px solid {COLOR_SCHEME['border']};">38 categories</td>
                    </tr>
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0; border-top:1px solid {COLOR_SCHEME['border']};">Plant Species</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right; border-top:1px solid {COLOR_SCHEME['border']};">14 species</td>
                    </tr>
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0; border-top:1px solid {COLOR_SCHEME['border']};">Image Size</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right; border-top:1px solid {COLOR_SCHEME['border']};">224 × 224 pixels</td>
                    </tr>
                    <tr>
                        <td style="color:{COLOR_SCHEME['muted']}; padding: 6px 0; border-top:1px solid {COLOR_SCHEME['border']};">Format</td>
                        <td style="color:{COLOR_SCHEME['title']}; text-align:right; border-top:1px solid {COLOR_SCHEME['border']};">JPG / PNG</td>
                    </tr>
                </table>
            </div>
            """,
            unsafe_allow_html=True,
        )

    spacer(28)

    # -------------------------------------------------------------------------
    # SECTION: SYSTEM ARCHITECTURE
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div class="section-title">🏗️ System Architecture</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="card">
            <div style="text-align: center; padding: 10px 0;">
                <div style="display: flex; align-items: center; justify-content: center; gap: 0; flex-wrap: wrap;">

                    <div style="background: rgba(59,130,246,0.15); border: 1px solid rgba(59,130,246,0.3);
                                border-radius: 14px; padding: 16px 20px; text-align: center; min-width: 130px;">
                        <div style="font-size: 1.6rem;">🌐</div>
                        <div style="font-weight: 700; color: {COLOR_SCHEME['title']}; font-size: 0.85rem; margin-top: 6px;">Data Sources</div>
                        <div style="color: {COLOR_SCHEME['muted']}; font-size: 0.72rem;">Weather API<br>Farm Sensors</div>
                    </div>

                    <div style="font-size: 1.5rem; color: {COLOR_SCHEME['muted']}; margin: 0 8px;">→</div>

                    <div style="background: rgba(245,158,11,0.15); border: 1px solid rgba(245,158,11,0.3);
                                border-radius: 14px; padding: 16px 20px; text-align: center; min-width: 130px;">
                        <div style="font-size: 1.6rem;">⚙️</div>
                        <div style="font-weight: 700; color: {COLOR_SCHEME['title']}; font-size: 0.85rem; margin-top: 6px;">Processing Layer</div>
                        <div style="color: {COLOR_SCHEME['muted']}; font-size: 0.72rem;">Python · Pandas<br>NumPy</div>
                    </div>

                    <div style="font-size: 1.5rem; color: {COLOR_SCHEME['muted']}; margin: 0 8px;">→</div>

                    <div style="background: rgba(34,197,94,0.15); border: 1px solid rgba(34,197,94,0.3);
                                border-radius: 14px; padding: 16px 20px; text-align: center; min-width: 130px;">
                        <div style="font-size: 1.6rem;">🧠</div>
                        <div style="font-weight: 700; color: {COLOR_SCHEME['title']}; font-size: 0.85rem; margin-top: 6px;">AI / ML Engine</div>
                        <div style="color: {COLOR_SCHEME['muted']}; font-size: 0.72rem;">scikit-learn<br>TensorFlow</div>
                    </div>

                    <div style="font-size: 1.5rem; color: {COLOR_SCHEME['muted']}; margin: 0 8px;">→</div>

                    <div style="background: rgba(139,92,246,0.15); border: 1px solid rgba(139,92,246,0.3);
                                border-radius: 14px; padding: 16px 20px; text-align: center; min-width: 130px;">
                        <div style="font-size: 1.6rem;">📊</div>
                        <div style="font-weight: 700; color: {COLOR_SCHEME['title']}; font-size: 0.85rem; margin-top: 6px;">Dashboard UI</div>
                        <div style="color: {COLOR_SCHEME['muted']}; font-size: 0.72rem;">Streamlit<br>Plotly</div>
                    </div>

                    <div style="font-size: 1.5rem; color: {COLOR_SCHEME['muted']}; margin: 0 8px;">→</div>

                    <div style="background: rgba(16,185,129,0.15); border: 1px solid rgba(16,185,129,0.3);
                                border-radius: 14px; padding: 16px 20px; text-align: center; min-width: 130px;">
                        <div style="font-size: 1.6rem;">👨‍🌾</div>
                        <div style="font-weight: 700; color: {COLOR_SCHEME['title']}; font-size: 0.85rem; margin-top: 6px;">End User</div>
                        <div style="color: {COLOR_SCHEME['muted']}; font-size: 0.72rem;">Farmer<br>Agronomist</div>
                    </div>

                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    spacer(28)

    # -------------------------------------------------------------------------
    # SECTION: FOOTER / ACKNOWLEDGEMENTS
    # -------------------------------------------------------------------------
    st.markdown(
        f"""
        <div class="card" style="text-align: center; padding: 28px;">
            <div style="font-size: 0.85rem; color: {COLOR_SCHEME['muted']}; line-height: 1.8;">
                <b style="color:{COLOR_SCHEME['title']};">Datasets:</b>
                PlantVillage (Penn State University) &nbsp;·&nbsp; Crop Recommendation (Kaggle / Atharva Ingle)<br>
                <b style="color:{COLOR_SCHEME['title']};">Weather Data:</b>
                OpenWeatherMap API (Free Tier)<br>
                <b style="color:{COLOR_SCHEME['title']};">Framework:</b>
                Built entirely in Python · Streamlit · TensorFlow · scikit-learn<br><br>
                <span style="font-size: 0.78rem; color: {COLOR_SCHEME['border']};">
                    {APP_NAME} v{VERSION} &nbsp;·&nbsp; Final Year B.Tech Project &nbsp;·&nbsp; Computer Science & Engineering
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
