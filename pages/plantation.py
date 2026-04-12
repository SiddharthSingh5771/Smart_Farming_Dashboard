# pages/plantation.py
# Plantation Page - Overview, Crop Recommendation, and Disease Detection

import json
import streamlit as st
import numpy as np
from pathlib import Path
from PIL import Image
import joblib
from tensorflow.keras.models import load_model
import plotly.graph_objects as go

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card,
    empty_state,
    result_display,
    apply_dark_plotly,
    progress_bar,
    section_title,
)

_ROOT = Path(__file__).parent.parent

# Load disease class labels from the JSON saved during training.
# Falls back to the hardcoded list if the file doesn't exist yet.
_CLASSES_FILE = _ROOT / "disease_classes.json"
if _CLASSES_FILE.exists():
    with open(_CLASSES_FILE) as _f:
        DISEASE_CLASSES = json.load(_f)
else:
    DISEASE_CLASSES = [
        'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
        'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 'Cherry_(including_sour)___healthy',
        'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 'Corn_(maize)___Common_rust_',
        'Corn_(maize)___Northern_Leaf_Blight', 'Corn_(maize)___healthy',
        'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
        'Grape___healthy',
        'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot', 'Peach___healthy',
        'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy',
        'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
        'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew',
        'Strawberry___Leaf_scorch', 'Strawberry___healthy',
        'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold',
        'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite', 'Tomato___Target_Spot',
        'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy',
    ]

DISEASE_TREATMENTS = {
    "Apple_scab"           : "Apply fungicides like captan or mancozeb. Remove fallen leaves.",
    "Black_rot"            : "Prune infected branches. Use copper-based fungicide sprays.",
    "Cedar_apple_rust"     : "Apply myclobutanil fungicide early in the season.",
    "Powdery_mildew"       : "Use sulfur or potassium bicarbonate sprays. Improve air circulation.",
    "Cercospora_leaf_spot" : "Apply mancozeb or chlorothalonil fungicide. Rotate crops.",
    "Common_rust"          : "Plant resistant varieties. Apply triazole fungicide if severe.",
    "Northern_Leaf_Blight" : "Use certified disease-free seeds. Apply strobilurin fungicide.",
    "Bacterial_spot"       : "Use copper-based bactericides. Avoid overhead irrigation.",
    "Early_blight"         : "Remove infected leaves. Apply chlorothalonil or mancozeb.",
    "Late_blight"          : "Apply metalaxyl-based fungicide immediately. Destroy infected plants.",
    "Leaf_Mold"            : "Improve ventilation. Apply copper fungicide.",
    "Septoria_leaf_spot"   : "Remove lower leaves. Apply mancozeb or chlorothalonil.",
    "Target_Spot"          : "Apply strobilurin or tebuconazole fungicide.",
    "Yellow_Leaf_Curl_Virus": "Control whitefly populations. Remove and destroy infected plants.",
    "mosaic_virus"         : "Remove infected plants. Control aphid vectors.",
    "Leaf_scorch"          : "Ensure adequate irrigation. Remove and destroy infected leaves.",
    "Haunglongbing"        : "No cure available. Remove affected trees and control psyllid insects.",
    "Esca"                 : "Prune infected wood. Apply systemic fungicide.",
    "Leaf_blight"          : "Apply copper fungicide. Avoid wetting foliage.",
    "healthy"              : "Plant appears healthy. Continue regular monitoring and care.",
}


def _get_treatment(disease_class: str) -> str:
    """Return treatment advice for the given disease class string.

    Matches on the disease part (after '___') only, so 'Apple___Black_rot'
    and 'Grape___Black_rot' don't accidentally share apple-specific advice.
    """
    # disease_class format: "Crop___Disease_name" or "Crop___healthy"
    parts = disease_class.split("___", 1)
    disease_part = parts[1] if len(parts) == 2 else disease_class
    for key, advice in DISEASE_TREATMENTS.items():
        if key.lower() in disease_part.lower():
            return advice
    return "Consult an agronomist for a detailed treatment plan."


@st.cache_resource
def _load_crop_model():
    try:
        return joblib.load(str(_ROOT / 'crop_app_model.pkl'))
    except FileNotFoundError:
        return None


@st.cache_resource
def _load_disease_model():
    try:
        return load_model(str(_ROOT / 'disease_model.h5'))
    except FileNotFoundError:
        return None


# =============================================================================
# SECTION HEADER HELPER
# =============================================================================

def _section_banner(icon, title, subtitle, accent):
    """Full-width banner that acts as a clear section divider."""
    st.markdown(
        f'<div style="background:linear-gradient(135deg,{accent}22 0%,rgba(15,23,42,0.4) 100%);'
        f'border:1px solid {accent}44;border-left:4px solid {accent};'
        f'border-radius:16px;padding:18px 22px;margin:8px 0 20px 0;'
        f'display:flex;align-items:center;gap:16px;">'
        f'<div style="font-size:2.4rem;">{icon}</div>'
        f'<div>'
        f'<div style="font-size:1.25rem;font-weight:800;'
        f'color:{COLOR_SCHEME["title"]};line-height:1.2;">{title}</div>'
        f'<div style="font-size:0.88rem;color:{COLOR_SCHEME["muted"]};margin-top:3px;">'
        f'{subtitle}</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# =============================================================================
# PAGE
# =============================================================================

def page_plantation():
    """
    Plantation management page.
    Shows Overview KPIs, Crop Recommendation, and Disease Detection.
    """
    page_title("Plantation", "Crop &amp; Disease Management")
    spacer(10)

    # -------------------------------------------------------------------------
    # FARM OVERVIEW KPIs
    # -------------------------------------------------------------------------
    k1, k2, k3, k4 = st.columns(4, gap="large")
    with k1:
        kpi_card("Total Cultivated Area", "450 ha",   "&#9650; +12%",        "green", "")
    with k2:
        kpi_card("Active Crops",          "12 Types", "Diverse portfolio",   "green", "")
    with k3:
        kpi_card("Harvest In Progress",   "3 Fields", "On schedule",         "amber", "")
    with k4:
        kpi_card("Soil Health Score",     "7.8 / 10", "Good condition",      "green", "")

    spacer(10)

    # -------------------------------------------------------------------------
    # CROP SCHEDULE EXPANDER
    # -------------------------------------------------------------------------
    with st.expander("View Active Crop Schedule &amp; Growth Chart", expanded=False):
        ov1, ov2 = st.columns([1.4, 1], gap="medium")

        with ov1:
            # Compact standalone title card
            st.markdown(
                '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
                '<div class="card-title" style="margin:0;padding:0;">'
                'Crop Growth Progress (%)</div>'
                '</div>',
                unsafe_allow_html=True,
            )

            weeks = ["Wk 1", "Wk 2", "Wk 3", "Wk 4", "Wk 5", "Wk 6", "Wk 7", "Wk 8"]
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=weeks, y=[10, 22, 35, 48, 62, 74, 85, 92],
                name="Rice &#8211; Field A",
                line=dict(color=COLOR_SCHEME["green"], width=3),
                mode="lines+markers", marker=dict(size=6),
            ))
            fig.add_trace(go.Scatter(
                x=weeks, y=[8, 18, 30, 44, 55, 68, 78, 88],
                name="Wheat &#8211; Field B",
                line=dict(color=COLOR_SCHEME["blue"], width=2, dash="dot"),
                mode="lines+markers", marker=dict(size=6),
            ))
            fig.add_trace(go.Scatter(
                x=weeks, y=[15, 28, 42, 56, 66, 72, 80, 95],
                name="Tomato &#8211; Field C",
                line=dict(color=COLOR_SCHEME["amber"], width=2),
                mode="lines+markers", marker=dict(size=6),
            ))
            fig.update_layout(
                yaxis=dict(range=[0, 105]),
                legend=dict(orientation="h", y=1.12, x=0),
            )
            st.plotly_chart(apply_dark_plotly(fig, 280), use_container_width=True)

        with ov2:
            # Compact standalone title card
            st.markdown(
                '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
                '<div class="card-title" style="margin:0;padding:0;">'
                'Soil Health Indicators</div>'
                '</div>',
                unsafe_allow_html=True,
            )
            spacer(8)
            progress_bar("Nitrogen (N) Level",   72, "green")
            progress_bar("Phosphorus (P) Level", 55, "amber")
            progress_bar("Potassium (K) Level",  81, "green")
            progress_bar("Organic Matter",        48, "amber")
            progress_bar("Moisture Content",      65, "blue")

        spacer(10)

        # Active crop schedule table — single complete card
        header_html = (
            f'<div style="display:flex;padding:8px 0;'
            f'border-bottom:2px solid {COLOR_SCHEME["border"]};'
            f'font-size:0.8rem;color:{COLOR_SCHEME["muted"]};'
            f'font-weight:600;text-transform:uppercase;">'
            f'<div style="flex:2;">Crop</div>'
            f'<div style="flex:2;">Field</div>'
            f'<div style="flex:1;text-align:center;">Sown</div>'
            f'<div style="flex:1;text-align:center;">Harvest</div>'
            f'<div style="flex:1;text-align:center;">Progress</div>'
            f'<div style="flex:1;text-align:right;">Status</div>'
            f'</div>'
        )

        crops_data = [
            ("Rice (Sona Masoori)", "Field A &#8211; North",   "Aug 01", "Nov 15", "92%",  "Growing",    "green"),
            ("Wheat (Sharbati)",    "Field B &#8211; South",   "Sep 10", "Jan 20", "88%",  "Growing",    "green"),
            ("Tomato (Hybrid)",     "Field C &#8211; East",    "Sep 15", "Dec 10", "65%",  "Attention",  "amber"),
            ("Potato (Jyoti)",      "Field D &#8211; West",    "Jul 20", "Oct 30", "100%", "Harvest",    "blue"),
            ("Maize (Pioneer)",     "Field E &#8211; Central", "Aug 25", "Nov 30", "41%",  "Low Growth", "red"),
        ]

        rows_html = ""
        for crop_name, field, sown, harvest, prog, status, color in crops_data:
            rows_html += (
                f'<div style="display:flex;align-items:center;'
                f'padding:10px 0;border-bottom:1px solid rgba(255,255,255,0.05);">'
                f'<div style="flex:2;font-weight:600;'
                f'color:{COLOR_SCHEME["title"]};font-size:0.9rem;">{crop_name}</div>'
                f'<div style="flex:2;color:{COLOR_SCHEME["muted"]};'
                f'font-size:0.85rem;">{field}</div>'
                f'<div style="flex:1;text-align:center;'
                f'color:{COLOR_SCHEME["muted"]};font-size:0.82rem;">{sown}</div>'
                f'<div style="flex:1;text-align:center;'
                f'color:{COLOR_SCHEME["text"]};font-size:0.82rem;">{harvest}</div>'
                f'<div style="flex:1;text-align:center;font-weight:700;'
                f'color:{COLOR_SCHEME["text"]};">{prog}</div>'
                f'<div style="flex:1;text-align:right;">'
                f'<span class="badge b-{color}">{status}</span>'
                f'</div>'
                f'</div>'
            )

        # Single complete card — header + rows in one st.markdown call
        st.markdown(
            f'<div class="card">'
            f'<div class="card-title">Active Crop Schedule</div>'
            f'{header_html}{rows_html}'
            f'</div>',
            unsafe_allow_html=True,
        )

    spacer(12)

    # =========================================================================
    # SECTION 1 — CROP RECOMMENDATION
    # =========================================================================
    _section_banner(
        "&#127807;",
        "AI Crop Recommendation",
        "Enter your soil &amp; climate parameters to get the best crop suggestion "
        "powered by Random Forest (99.09% accuracy)",
        COLOR_SCHEME["green"],
    )

    crop_model = _load_crop_model()

    if crop_model:
        cr_left, cr_right = st.columns([1, 1.6], gap="large")

        with cr_left:
            # Compact standalone title card
            st.markdown(
                '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
                '<div class="card-title" style="margin:0;padding:0;">'
                'Soil &amp; Climate Parameters</div>'
                '</div>',
                unsafe_allow_html=True,
            )

            N        = st.number_input("Nitrogen (N)",      0,    140,   50,    key="cr_N")
            P        = st.number_input("Phosphorus (P)",    5,    145,   50,    key="cr_P")
            K        = st.number_input("Potassium (K)",     5,    205,   50,    key="cr_K")
            temp     = st.number_input("Temperature (°C)",  8.0,  45.0,  25.0,  key="cr_T")
            humidity = st.number_input("Humidity (%)",      14.0, 100.0, 70.0,  key="cr_H")
            ph       = st.number_input("pH Level",          3.0,  10.0,  6.5,   key="cr_ph")
            rain     = st.number_input("Rainfall (mm)",     20.0, 300.0, 100.0, key="cr_R")

            if st.button("&#127807; Recommend Crop", use_container_width=True, key="cr_btn"):
                features = np.array([[N, P, K, temp, humidity, ph, rain]])
                predicted = crop_model.predict(features)[0]
                try:
                    proba    = crop_model.predict_proba(features)[0]
                    classes  = crop_model.classes_
                    top3_idx = np.argsort(proba)[::-1][:3]
                    top3     = [(classes[i], proba[i]) for i in top3_idx]
                except AttributeError:
                    top3 = [(predicted, 1.0)]
                st.session_state["crop_result"] = predicted
                st.session_state["crop_top3"]   = top3
                st.session_state["crop_inputs"] = (N, P, K, temp, humidity, ph, rain)

        with cr_right:
            if "crop_result" in st.session_state:
                crop_name = st.session_state["crop_result"].capitalize()
                top3      = st.session_state.get("crop_top3", [])
                inputs    = st.session_state.get("crop_inputs", ())

                # Primary result — single complete card
                top3      = st.session_state.get("crop_top3", [])
                top_prob  = top3[0][1] if top3 else 0
                if top_prob >= 0.70:
                    yield_badge = '<span class="badge b-green">High Yield Expected</span>'
                elif top_prob >= 0.50:
                    yield_badge = '<span class="badge b-amber">Moderate Yield Expected</span>'
                else:
                    yield_badge = '<span class="badge b-gray">Low Confidence — Verify Inputs</span>'
                st.markdown(
                    f'<div class="card" style="text-align:center;padding:28px 20px;">'
                    f'<div style="font-size:3rem;margin-bottom:10px;">&#127806;</div>'
                    f'<div style="font-size:0.85rem;color:{COLOR_SCHEME["muted"]};'
                    f'margin-bottom:6px;">Recommended Crop</div>'
                    f'<div style="font-size:2.4rem;font-weight:800;'
                    f'color:{COLOR_SCHEME["title"]};margin-bottom:14px;">{crop_name}</div>'
                    f'{yield_badge}'
                    f'</div>',
                    unsafe_allow_html=True,
                )

                spacer(10)

                # Alternative crops — single complete card
                if len(top3) > 1:
                    alt_rows = ""
                    for i, (alt_crop, prob) in enumerate(top3[1:], 2):
                        pct       = int(prob * 100)
                        bar_color = COLOR_SCHEME["blue"] if i == 2 else COLOR_SCHEME["amber"]
                        alt_rows += (
                            f'<div style="margin-bottom:14px;">'
                            f'<div style="display:flex;justify-content:space-between;'
                            f'font-size:0.88rem;margin-bottom:5px;">'
                            f'<span style="color:{COLOR_SCHEME["text"]};">'
                            f'#{i} {alt_crop.capitalize()}</span>'
                            f'<span style="font-weight:600;color:{COLOR_SCHEME["muted"]};">'
                            f'{pct}%</span>'
                            f'</div>'
                            f'<div style="width:100%;height:10px;'
                            f'background:rgba(255,255,255,0.08);'
                            f'border-radius:5px;overflow:hidden;">'
                            f'<div style="width:{pct}%;height:100%;'
                            f'background:{bar_color};border-radius:5px;"></div>'
                            f'</div>'
                            f'</div>'
                        )

                    st.markdown(
                        f'<div class="card" style="padding:14px 18px;">'
                        f'<div class="card-title" style="margin-bottom:12px;">'
                        f'Alternative Recommendations</div>'
                        f'{alt_rows}'
                        f'</div>',
                        unsafe_allow_html=True,
                    )

                # Input summary
                if inputs:
                    N_, P_, K_, T_, H_, pH_, R_ = inputs
                    st.markdown(
                        f'<div style="padding:12px 16px;'
                        f'background:rgba(255,255,255,0.03);'
                        f'border-radius:12px;'
                        f'border:1px solid {COLOR_SCHEME["border"]};margin-top:10px;">'
                        f'<div style="font-size:0.78rem;color:{COLOR_SCHEME["muted"]};'
                        f'font-weight:600;margin-bottom:8px;">INPUT SUMMARY</div>'
                        f'<div style="display:grid;grid-template-columns:1fr 1fr;'
                        f'gap:6px;font-size:0.82rem;color:{COLOR_SCHEME["text"]};">'
                        f'<span>N: {N_} | P: {P_} | K: {K_}</span>'
                        f'<span>Temp: {T_}&#176;C | Humidity: {H_}%</span>'
                        f'<span>pH: {pH_}</span>'
                        f'<span>Rainfall: {R_} mm</span>'
                        f'</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
            else:
                # Empty state card
                st.markdown(
                    f'<div class="card" style="text-align:center;padding:80px 20px;">'
                    f'<div style="font-size:3rem;margin-bottom:14px;">&#127807;</div>'
                    f'<div style="color:{COLOR_SCHEME["muted"]};font-size:0.95rem;">'
                    f'Enter soil parameters on the left and click<br>'
                    f'<strong style="color:{COLOR_SCHEME["title"]};">Recommend Crop</strong>'
                    f' to see AI results</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
    else:
        st.error(
            "Crop model not found. Run `train_crop_model.py` to generate `crop_app_model.pkl`."
        )

    spacer(24)

    # =========================================================================
    # SECTION 2 — DISEASE DETECTION
    # =========================================================================
    _section_banner(
        "&#129440;",
        "Plant Disease Detection",
        "Upload a leaf photo to detect diseases using MobileNetV2 deep learning "
        "(87.5% accuracy) with treatment advice",
        COLOR_SCHEME["amber"],
    )

    disease_model = _load_disease_model()

    if disease_model:
        dd_left, dd_right = st.columns([1, 1.3], gap="large")

        with dd_left:
            # Compact standalone title card
            st.markdown(
                '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
                '<div class="card-title" style="margin:0;padding:0;">'
                'Upload Plant Leaf Image</div>'
                '</div>',
                unsafe_allow_html=True,
            )

            uploaded_file = st.file_uploader(
                "Choose an image (JPG / PNG)",
                type=["jpg", "png", "jpeg"],
                key="dd_upload",
            )

            if uploaded_file:
                image = Image.open(uploaded_file)
                st.image(image, caption="Uploaded Image", use_container_width=True)

                if st.button("&#128300; Analyze Disease", use_container_width=True, key="dd_btn"):
                    with st.spinner("Analyzing leaf image..."):
                        img       = image.resize((224, 224))
                        img_array = np.array(img)
                        # Handle RGBA (4-channel) → RGB
                        if img_array.ndim == 3 and img_array.shape[-1] == 4:
                            img_array = img_array[..., :3]
                        # Handle grayscale (2-D or single-channel) → RGB
                        elif img_array.ndim == 2:
                            img_array = np.stack([img_array] * 3, axis=-1)
                        elif img_array.ndim == 3 and img_array.shape[-1] == 1:
                            img_array = np.concatenate([img_array] * 3, axis=-1)
                        img_array = np.expand_dims(img_array / 255.0, axis=0)

                        predictions = disease_model.predict(img_array)
                        top_idx     = int(np.argmax(predictions))
                        top_conf    = float(np.max(predictions))
                        top3_idx    = np.argsort(predictions[0])[::-1][:3]
                        top3        = [
                            (DISEASE_CLASSES[i], float(predictions[0][i]))
                            for i in top3_idx
                        ]
                        st.session_state["disease_result"] = {
                            "class": DISEASE_CLASSES[top_idx],
                            "conf" : top_conf,
                            "top3" : top3,
                        }

        with dd_right:
            if "disease_result" in st.session_state:
                res        = st.session_state["disease_result"]
                raw_name   = res["class"]
                disp_name  = raw_name.replace("___", " &#8211; ").replace("_", " ")
                is_healthy = "healthy" in raw_name.lower()
                accent     = COLOR_SCHEME["green"] if is_healthy else COLOR_SCHEME["red"]
                icon       = "&#9989;" if is_healthy else "&#9888;&#65039;"
                treatment  = _get_treatment(raw_name)
                bclass     = "b-green" if is_healthy else "b-red"

                # Primary result — single complete card
                st.markdown(
                    f'<div class="card" style="text-align:center;padding:28px 20px;'
                    f'border-color:{accent}44;">'
                    f'<div style="font-size:2.8rem;">{icon}</div>'
                    f'<div style="font-size:0.85rem;color:{COLOR_SCHEME["muted"]};'
                    f'margin:10px 0 4px 0;">Detected Condition</div>'
                    f'<div style="font-size:1.6rem;font-weight:800;color:{accent};'
                    f'line-height:1.3;margin-bottom:10px;">{disp_name}</div>'
                    f'<span class="badge {bclass}">'
                    f'Confidence: {res["conf"]*100:.1f}%</span>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

                spacer(10)

                # Treatment card
                if not is_healthy:
                    st.markdown(
                        f'<div style="padding:16px 18px;'
                        f'background:rgba(239,68,68,0.08);'
                        f'border-radius:14px;'
                        f'border-left:4px solid {COLOR_SCHEME["red"]};'
                        f'margin-bottom:14px;">'
                        f'<div style="font-weight:700;color:{COLOR_SCHEME["red"]};'
                        f'font-size:0.92rem;margin-bottom:8px;">'
                        f'&#128138; Treatment Recommendation</div>'
                        f'<div style="font-size:0.87rem;color:{COLOR_SCHEME["text"]};'
                        f'line-height:1.7;">{treatment}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )

                # Alternative matches — single complete card
                top3 = res.get("top3", [])
                if len(top3) > 1:
                    alt_rows = ""
                    for alt_class, alt_conf in top3[1:]:
                        alt_name = alt_class.replace("___", " &#8211; ").replace("_", " ")
                        alt_pct  = int(alt_conf * 100)
                        alt_rows += (
                            f'<div style="margin-bottom:10px;">'
                            f'<div style="display:flex;justify-content:space-between;'
                            f'font-size:0.82rem;margin-bottom:4px;">'
                            f'<span style="color:{COLOR_SCHEME["text"]};">{alt_name}</span>'
                            f'<span style="color:{COLOR_SCHEME["muted"]};">{alt_pct}%</span>'
                            f'</div>'
                            f'<div style="width:100%;height:8px;'
                            f'background:rgba(255,255,255,0.08);'
                            f'border-radius:4px;overflow:hidden;">'
                            f'<div style="width:{alt_pct}%;height:100%;'
                            f'background:{COLOR_SCHEME["blue"]};border-radius:4px;"></div>'
                            f'</div>'
                            f'</div>'
                        )

                    st.markdown(
                        f'<div class="card" style="padding:14px 18px;">'
                        f'<div class="card-title" style="margin-bottom:12px;">'
                        f'Other Possible Matches</div>'
                        f'{alt_rows}'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
            else:
                # Empty state card
                st.markdown(
                    f'<div class="card" style="text-align:center;padding:80px 20px;">'
                    f'<div style="font-size:3rem;margin-bottom:14px;">&#128269;</div>'
                    f'<div style="color:{COLOR_SCHEME["muted"]};font-size:0.95rem;">'
                    f'Upload a leaf image on the left and click<br>'
                    f'<strong style="color:{COLOR_SCHEME["title"]};">Analyze Disease</strong>'
                    f' to see AI results</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
    else:
        st.error(
            "Disease model not found. Run `train_disease_model.py` to generate `disease_model.h5`."
        )

    spacer(24)