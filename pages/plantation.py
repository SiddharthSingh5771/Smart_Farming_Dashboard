# pages/plantation.py
# Plantation Page - Crop recommendation and disease detection

import logging
import streamlit as st
import numpy as np
from PIL import Image
import joblib
from tensorflow.keras.models import load_model

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card,
    empty_state,
)

try:
    from config import (
        CROP_MODEL_ACCURACY, DISEASE_MODEL_ACCURACY,
        CROP_MODEL_CLASSES, DISEASE_MODEL_CLASSES,
        CROP_DATASET_SIZE, DISEASE_DATASET_SIZE,
    )
except ImportError:
    CROP_MODEL_ACCURACY = 99.09
    DISEASE_MODEL_ACCURACY = 87.50
    CROP_MODEL_CLASSES = 22
    DISEASE_MODEL_CLASSES = 38
    CROP_DATASET_SIZE = 2200
    DISEASE_DATASET_SIZE = 43444

logger = logging.getLogger(__name__)

# Disease classification labels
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
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy'
]

# Crop emoji map for result display
CROP_EMOJI = {
    'rice': '🌾', 'maize': '🌽', 'chickpea': '🫘', 'kidneybeans': '🫘',
    'pigeonpeas': '🌿', 'mothbeans': '🌿', 'mungbean': '🌿', 'blackgram': '🌿',
    'lentil': '🌿', 'pomegranate': '🍎', 'banana': '🍌', 'mango': '🥭',
    'grapes': '🍇', 'watermelon': '🍉', 'muskmelon': '🍈', 'apple': '🍎',
    'orange': '🍊', 'papaya': '🍈', 'coconut': '🥥', 'cotton': '☁️',
    'jute': '🌿', 'coffee': '☕', 'wheat': '🌾', 'sugarcane': '🎋',
}

# All 22 crops with emoji for the showcase grid
ALL_CROPS = [
    ('🌾', 'Rice'), ('🌽', 'Maize'), ('🫘', 'Chickpea'), ('🫘', 'Kidneybeans'),
    ('🌿', 'Pigeonpeas'), ('🌿', 'Mungbean'), ('🌿', 'Blackgram'), ('🌿', 'Lentil'),
    ('🍎', 'Pomegranate'), ('🍌', 'Banana'), ('🥭', 'Mango'), ('🍇', 'Grapes'),
    ('🍉', 'Watermelon'), ('🍈', 'Muskmelon'), ('🍎', 'Apple'), ('🍊', 'Orange'),
    ('🍈', 'Papaya'), ('🥥', 'Coconut'), ('☁️', 'Cotton'), ('🌿', 'Jute'),
    ('☕', 'Coffee'), ('🌾', 'Wheat'),
]

# Plant species for disease detection showcase
PLANT_SPECIES = [
    ('🍎', 'Apple', '4 conditions'),
    ('🫐', 'Blueberry', '1 condition'),
    ('🍒', 'Cherry', '2 conditions'),
    ('🌽', 'Corn', '4 conditions'),
    ('🍇', 'Grape', '4 conditions'),
    ('🍊', 'Orange', '1 condition'),
    ('🍑', 'Peach', '2 conditions'),
    ('🫑', 'Pepper', '2 conditions'),
    ('🥔', 'Potato', '3 conditions'),
    ('🍓', 'Raspberry', '1 condition'),
    ('🌱', 'Soybean', '1 condition'),
    ('🎃', 'Squash', '1 condition'),
    ('🍓', 'Strawberry', '2 conditions'),
    ('🍅', 'Tomato', '10 conditions'),
]


@st.cache_resource
def load_ml_models():
    """Load ML models with caching."""
    crop_model = None
    disease_model = None

    try:
        crop_model = joblib.load('crop_app_model.pkl')
    except FileNotFoundError:
        pass
    except Exception as e:
        st.error(f"Error loading crop model: {str(e)}")

    try:
        disease_model = load_model('disease_model.h5')
    except FileNotFoundError:
        pass
    except Exception as e:
        st.error(f"Error loading disease model: {str(e)}")

    return crop_model, disease_model


def page_plantation():
    """
    Plantation management page with crop recommendation and disease detection.
    """
    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Plantation", "Crop & Disease Management")
    spacer(10)

    # -------------------------------------------------------------------------
    # TAB NAVIGATION
    # -------------------------------------------------------------------------
    tabs = st.tabs(["📊 Overview", "🌿 Crop Recommendation", "🦠 Disease Detection"])

    # =========================================================================
    # TAB 1: OVERVIEW
    # =========================================================================
    with tabs[0]:
        k1, k2, k3, k4 = st.columns(4, gap="large")

        with k1:
            kpi_card("Total Cultivated Area", "450 Hectares", "▲ +12%", "green", "")
        with k2:
            kpi_card("Active Crops", "12 Types", "Diverse portfolio", "green", "")
        with k3:
            kpi_card("Harvest in Progress", "3 Fields", "On schedule", "amber", "")
        with k4:
            kpi_card("Soil Health Score", "7.8/10", "Good", "green", "")

        spacer(24)

        st.markdown(
            f"""
            <div class="card" style="text-align:center; padding:40px 20px;">
                <div style="font-size:3rem; margin-bottom:15px;">🌱</div>
                <div style="font-size:1.1rem; color:{COLOR_SCHEME['title']}; margin-bottom:10px;">
                    Plantation Analytics Coming Soon
                </div>
                <div style="color:{COLOR_SCHEME['muted']};">
                    Detailed crop performance, growth tracking, and yield predictions
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # =========================================================================
    # TAB 2: CROP RECOMMENDATION
    # =========================================================================
    with tabs[1]:
        crop_model, _ = load_ml_models()

        # --- HERO BANNER ---
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, rgba(22,101,52,0.4) 0%, rgba(21,128,61,0.2) 50%, rgba(15,23,42,0.3) 100%);
                border: 1px solid rgba(34,197,94,0.3);
                border-radius: 20px;
                padding: 28px 32px;
                margin-bottom: 24px;
                position: relative;
                overflow: hidden;
            ">
                <div style="position:absolute;top:-20px;right:-20px;font-size:8rem;opacity:0.06;">🌲</div>
                <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:20px;">
                    <div style="display:flex; align-items:center; gap:16px;">
                        <div style="font-size:3rem;">🌲</div>
                        <div>
                            <div style="font-size:1.4rem; font-weight:800; color:{COLOR_SCHEME['title']};">
                                AI Crop Recommendation
                            </div>
                            <div style="color:{COLOR_SCHEME['muted']}; font-size:0.9rem; margin-top:4px;">
                                Random Forest Classifier · Trained on {CROP_DATASET_SIZE:,} agricultural records
                            </div>
                        </div>
                    </div>
                    <div style="display:flex; gap:24px; flex-wrap:wrap;">
                        <div style="text-align:center; background:rgba(34,197,94,0.1);
                                    border:1px solid rgba(34,197,94,0.2); border-radius:14px; padding:12px 20px;">
                            <div style="font-size:1.8rem; font-weight:800; color:{COLOR_SCHEME['green']};">
                                {CROP_MODEL_ACCURACY}%
                            </div>
                            <div style="font-size:0.72rem; color:{COLOR_SCHEME['muted']};">Test Accuracy</div>
                        </div>
                        <div style="text-align:center; background:rgba(255,255,255,0.05);
                                    border:1px solid {COLOR_SCHEME['border']}; border-radius:14px; padding:12px 20px;">
                            <div style="font-size:1.8rem; font-weight:800; color:{COLOR_SCHEME['title']};">
                                {CROP_MODEL_CLASSES}
                            </div>
                            <div style="font-size:0.72rem; color:{COLOR_SCHEME['muted']};">Crop Classes</div>
                        </div>
                        <div style="text-align:center; background:rgba(255,255,255,0.05);
                                    border:1px solid {COLOR_SCHEME['border']}; border-radius:14px; padding:12px 20px;">
                            <div style="font-size:1.8rem; font-weight:800; color:{COLOR_SCHEME['title']};">7</div>
                            <div style="font-size:0.72rem; color:{COLOR_SCHEME['muted']};">Input Features</div>
                        </div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if crop_model:
            col_form, col_result = st.columns([1, 1.6], gap="large")

            # --- INPUT FORM ---
            with col_form:
                st.markdown(
                    f"""
                    <div style="background:rgba(34,197,94,0.05); border:1px solid rgba(34,197,94,0.15);
                                border-radius:16px; padding:20px 22px; margin-bottom:16px;">
                        <div style="font-size:1rem; font-weight:700; color:{COLOR_SCHEME['title']};
                                    margin-bottom:16px; display:flex; align-items:center; gap:8px;">
                            🌱 Enter Soil & Climate Data
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                col_n, col_p = st.columns(2)
                with col_n:
                    N = st.number_input(
                        "Nitrogen (N) — kg/ha",
                        min_value=0, max_value=140, value=50,
                        help="Nitrogen content in the soil. Range: 0–140 kg/ha",
                    )
                with col_p:
                    P = st.number_input(
                        "Phosphorus (P) — kg/ha",
                        min_value=5, max_value=145, value=50,
                        help="Phosphorus content in the soil. Range: 5–145 kg/ha",
                    )

                col_k, col_ph = st.columns(2)
                with col_k:
                    K = st.number_input(
                        "Potassium (K) — kg/ha",
                        min_value=5, max_value=205, value=50,
                        help="Potassium content in the soil. Range: 5–205 kg/ha",
                    )
                with col_ph:
                    ph = st.number_input(
                        "Soil pH Level",
                        min_value=3.0, max_value=10.0, value=6.5, step=0.1,
                        help="Soil acidity/alkalinity. Neutral = 7.0",
                    )

                col_t, col_h = st.columns(2)
                with col_t:
                    temp = st.number_input(
                        "Temperature (°C)",
                        min_value=8.0, max_value=45.0, value=25.0, step=0.5,
                        help="Average ambient temperature",
                    )
                with col_h:
                    humidity = st.number_input(
                        "Humidity (%)",
                        min_value=14.0, max_value=100.0, value=70.0, step=0.5,
                        help="Relative humidity percentage",
                    )

                rain = st.slider(
                    "Rainfall (mm)",
                    min_value=20.0, max_value=300.0, value=100.0, step=5.0,
                    help="Average annual rainfall in millimeters",
                )

                spacer(8)

                # Validation
                validation_errors = []
                if not (0 <= N <= 140):
                    validation_errors.append("Nitrogen must be between 0–140 kg/ha")
                if not (5 <= P <= 145):
                    validation_errors.append("Phosphorus must be between 5–145 kg/ha")
                if not (5 <= K <= 205):
                    validation_errors.append("Potassium must be between 5–205 kg/ha")
                if not (3.0 <= ph <= 10.0):
                    validation_errors.append("pH must be between 3.0–10.0")

                for err in validation_errors:
                    st.warning(f"⚠️ {err}")

                if st.button(
                    "🌱 Get Crop Recommendation",
                    use_container_width=True,
                    disabled=len(validation_errors) > 0,
                ):
                    features = np.array([[N, P, K, temp, humidity, ph, rain]])
                    prediction = crop_model.predict(features)[0]
                    st.session_state['crop_result'] = prediction
                    logger.info("Crop recommended: %s", prediction)

            # --- RESULT PANEL ---
            with col_result:
                if 'crop_result' in st.session_state:
                    crop = st.session_state['crop_result']
                    emoji = CROP_EMOJI.get(crop.lower(), '🌾')

                    st.markdown(
                        f"""
                        <div style="background:linear-gradient(135deg,rgba(22,101,52,0.35) 0%,rgba(15,23,42,0.4) 100%);
                                    border:2px solid rgba(34,197,94,0.4); border-radius:20px;
                                    padding:40px 30px; text-align:center; margin-bottom:20px;
                                    animation: fadeIn 0.5s ease-out;">
                            <div style="font-size:5rem; margin-bottom:12px;">{emoji}</div>
                            <div style="font-size:0.85rem; color:{COLOR_SCHEME['muted']}; margin-bottom:8px;
                                        text-transform:uppercase; letter-spacing:1px;">
                                Recommended Crop
                            </div>
                            <div style="font-size:2.8rem; font-weight:900;
                                        background:linear-gradient(to right,#4ade80,#22c55e);
                                        -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                                        line-height:1.1; margin-bottom:16px;">
                                {crop.capitalize()}
                            </div>
                            <span class="badge b-green" style="font-size:0.8rem; padding:6px 16px;">
                                ✅ High Yield Expected
                            </span>
                            <div style="margin-top:20px; padding:12px 16px;
                                        background:rgba(255,255,255,0.05); border-radius:10px;
                                        font-size:0.78rem; color:{COLOR_SCHEME['muted']};">
                                Predicted with <b style="color:{COLOR_SCHEME['green']};">{CROP_MODEL_ACCURACY}%</b>
                                accuracy · {CROP_DATASET_SIZE:,} training records
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    # Input summary
                    st.markdown(
                        f"""
                        <div style="background:rgba(255,255,255,0.03); border:1px solid {COLOR_SCHEME['border']};
                                    border-radius:14px; padding:16px 18px;">
                            <div style="font-size:0.85rem; font-weight:600; color:{COLOR_SCHEME['title']};
                                        margin-bottom:12px;">📋 Your Input Summary</div>
                            <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:10px;">
                                <div style="text-align:center;">
                                    <div style="font-size:1.1rem; font-weight:700; color:{COLOR_SCHEME['green']};">{N}</div>
                                    <div style="font-size:0.7rem; color:{COLOR_SCHEME['muted']};">N (kg/ha)</div>
                                </div>
                                <div style="text-align:center;">
                                    <div style="font-size:1.1rem; font-weight:700; color:{COLOR_SCHEME['blue']};">{P}</div>
                                    <div style="font-size:0.7rem; color:{COLOR_SCHEME['muted']};">P (kg/ha)</div>
                                </div>
                                <div style="text-align:center;">
                                    <div style="font-size:1.1rem; font-weight:700; color:{COLOR_SCHEME['amber']};">{K}</div>
                                    <div style="font-size:0.7rem; color:{COLOR_SCHEME['muted']};">K (kg/ha)</div>
                                </div>
                                <div style="text-align:center;">
                                    <div style="font-size:1.1rem; font-weight:700; color:{COLOR_SCHEME['title']};">{temp}°C</div>
                                    <div style="font-size:0.7rem; color:{COLOR_SCHEME['muted']};">Temp</div>
                                </div>
                                <div style="text-align:center;">
                                    <div style="font-size:1.1rem; font-weight:700; color:{COLOR_SCHEME['title']};">{humidity}%</div>
                                    <div style="font-size:0.7rem; color:{COLOR_SCHEME['muted']};">Humidity</div>
                                </div>
                                <div style="text-align:center;">
                                    <div style="font-size:1.1rem; font-weight:700; color:{COLOR_SCHEME['title']};">{ph}</div>
                                    <div style="font-size:0.7rem; color:{COLOR_SCHEME['muted']};">pH</div>
                                </div>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                else:
                    # Showcase: all 22 possible crops
                    st.markdown(
                        f"""
                        <div style="background:rgba(255,255,255,0.03); border:1px solid {COLOR_SCHEME['border']};
                                    border-radius:16px; padding:20px 22px; margin-bottom:16px;">
                            <div style="font-size:0.9rem; font-weight:600; color:{COLOR_SCHEME['title']};
                                        margin-bottom:14px;">
                                🌍 22 Crops This Model Can Predict
                            </div>
                            <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:8px;">
                        """,
                        unsafe_allow_html=True,
                    )
                    crop_grid_html = ""
                    for emoji, name in ALL_CROPS:
                        crop_grid_html += f"""
                        <div style="background:rgba(34,197,94,0.07); border:1px solid rgba(34,197,94,0.12);
                                    border-radius:10px; padding:8px 6px; text-align:center;">
                            <div style="font-size:1.3rem;">{emoji}</div>
                            <div style="font-size:0.68rem; color:{COLOR_SCHEME['muted']}; margin-top:3px;">{name}</div>
                        </div>"""
                    st.markdown(
                        crop_grid_html + "</div></div>",
                        unsafe_allow_html=True,
                    )

                    st.markdown(
                        f"""
                        <div style="text-align:center; padding:24px; border:2px dashed rgba(34,197,94,0.2);
                                    border-radius:16px; margin-top:8px;">
                            <div style="font-size:2rem; margin-bottom:8px;">👈</div>
                            <div style="color:{COLOR_SCHEME['muted']}; font-size:0.9rem;">
                                Enter soil & climate parameters on the left<br>then click
                                <b style="color:{COLOR_SCHEME['green']};">Get Crop Recommendation</b>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
        else:
            st.error(
                "Crop model not found. Run `python train_crop_model.py` to generate `crop_app_model.pkl`."
            )

    # =========================================================================
    # TAB 3: DISEASE DETECTION
    # =========================================================================
    with tabs[2]:
        _, disease_model = load_ml_models()

        # --- HERO BANNER ---
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, rgba(245,158,11,0.25) 0%, rgba(239,68,68,0.1) 50%, rgba(15,23,42,0.3) 100%);
                border: 1px solid rgba(245,158,11,0.3);
                border-radius: 20px;
                padding: 28px 32px;
                margin-bottom: 24px;
                position: relative;
                overflow: hidden;
            ">
                <div style="position:absolute;top:-20px;right:-20px;font-size:8rem;opacity:0.06;">🧠</div>
                <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:20px;">
                    <div style="display:flex; align-items:center; gap:16px;">
                        <div style="font-size:3rem;">🧠</div>
                        <div>
                            <div style="font-size:1.4rem; font-weight:800; color:{COLOR_SCHEME['title']};">
                                AI Plant Disease Detection
                            </div>
                            <div style="color:{COLOR_SCHEME['muted']}; font-size:0.9rem; margin-top:4px;">
                                MobileNetV2 Transfer Learning · PlantVillage · {DISEASE_DATASET_SIZE:,} leaf images
                            </div>
                        </div>
                    </div>
                    <div style="display:flex; gap:24px; flex-wrap:wrap;">
                        <div style="text-align:center; background:rgba(245,158,11,0.1);
                                    border:1px solid rgba(245,158,11,0.25); border-radius:14px; padding:12px 20px;">
                            <div style="font-size:1.8rem; font-weight:800; color:{COLOR_SCHEME['amber']};">
                                {DISEASE_MODEL_ACCURACY}%
                            </div>
                            <div style="font-size:0.72rem; color:{COLOR_SCHEME['muted']};">Val. Accuracy</div>
                        </div>
                        <div style="text-align:center; background:rgba(255,255,255,0.05);
                                    border:1px solid {COLOR_SCHEME['border']}; border-radius:14px; padding:12px 20px;">
                            <div style="font-size:1.8rem; font-weight:800; color:{COLOR_SCHEME['title']};">
                                {DISEASE_MODEL_CLASSES}
                            </div>
                            <div style="font-size:0.72rem; color:{COLOR_SCHEME['muted']};">Disease Classes</div>
                        </div>
                        <div style="text-align:center; background:rgba(255,255,255,0.05);
                                    border:1px solid {COLOR_SCHEME['border']}; border-radius:14px; padding:12px 20px;">
                            <div style="font-size:1.8rem; font-weight:800; color:{COLOR_SCHEME['title']};">14</div>
                            <div style="font-size:0.72rem; color:{COLOR_SCHEME['muted']};">Plant Species</div>
                        </div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if disease_model:
            col_upload, col_detect = st.columns([1, 1.6], gap="large")

            # --- UPLOAD PANEL ---
            with col_upload:
                st.markdown(
                    f"""
                    <div style="background:rgba(245,158,11,0.05); border:1px solid rgba(245,158,11,0.15);
                                border-radius:16px; padding:20px 22px; margin-bottom:16px;">
                        <div style="font-size:1rem; font-weight:700; color:{COLOR_SCHEME['title']};
                                    margin-bottom:4px;">
                            📷 Upload Plant Leaf Image
                        </div>
                        <div style="font-size:0.78rem; color:{COLOR_SCHEME['muted']};">
                            Supports JPG, PNG, JPEG · Max 200 MB
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                uploaded_file = st.file_uploader(
                    "Choose a leaf image",
                    type=["jpg", "png", "jpeg"],
                    label_visibility="collapsed",
                )

                if uploaded_file:
                    # Clear previous result if new file is detected
                    if "last_uploaded" not in st.session_state or st.session_state["last_uploaded"] != uploaded_file.name:
                        if 'disease_result' in st.session_state:
                            del st.session_state['disease_result']
                        st.session_state["last_uploaded"] = uploaded_file.name

                    try:
                        image = Image.open(uploaded_file)
                        st.image(image, caption="Uploaded Leaf Image", use_container_width=True)
                        spacer(8)
                    except Exception as e:
                        st.error(f"Error opening image: {str(e)}")
                        uploaded_file = None

                    if st.button("🔍 Analyze for Disease", use_container_width=True):
                        with st.spinner("Analyzing leaf image..."):
                            img = image.resize((224, 224))
                            img_array = np.array(img)
                            if img_array.shape[-1] == 4:
                                img_array = img_array[..., :3]
                            img_array = np.expand_dims(img_array / 255.0, axis=0)
                            predictions = disease_model.predict(img_array)
                            idx = np.argmax(predictions)
                            st.session_state['disease_result'] = {
                                "class": DISEASE_CLASSES[idx],
                                "conf": float(np.max(predictions)),
                                "all_probs": predictions[0],
                            }

                st.markdown(
                    f"""
                    <div style="margin-top:16px; padding:14px; background:rgba(255,255,255,0.03);
                                border:1px solid {COLOR_SCHEME['border']}; border-radius:12px;
                                font-size:0.78rem; color:{COLOR_SCHEME['muted']}; line-height:1.7;">
                        <b style="color:{COLOR_SCHEME['title']};">Tips for best results:</b><br>
                        • Use clear, well-lit images of single leaves<br>
                        • Avoid blurry or heavily shadowed photos<br>
                        • Centre the leaf in the frame<br>
                        • Supported plants: Apple, Corn, Grape, Tomato, Potato +9 more
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            # --- RESULT PANEL ---
            with col_detect:
                if 'disease_result' in st.session_state:
                    res = st.session_state['disease_result']
                    name = res['class'].replace("___", " — ").replace("_", " ")
                    is_healthy = "healthy" in name.lower()
                    accent = COLOR_SCHEME['green'] if is_healthy else COLOR_SCHEME['red']
                    icon = "✅" if is_healthy else "⚠️"
                    conf_pct = res['conf'] * 100

                    st.markdown(
                        f"""
                        <div style="background:linear-gradient(135deg,
                                    {'rgba(34,197,94,0.15)' if is_healthy else 'rgba(239,68,68,0.15)'} 0%,
                                    rgba(15,23,42,0.4) 100%);
                                    border:2px solid {accent}40; border-radius:20px;
                                    padding:36px 28px; text-align:center; margin-bottom:20px;">
                            <div style="font-size:4rem; margin-bottom:10px;">{icon}</div>
                            <div style="font-size:0.8rem; color:{COLOR_SCHEME['muted']}; margin-bottom:8px;
                                        text-transform:uppercase; letter-spacing:1px;">
                                Diagnosis Result
                            </div>
                            <div style="font-size:1.6rem; font-weight:800; color:{accent};
                                        line-height:1.2; margin-bottom:20px;">
                                {name}
                            </div>
                            <div style="margin-bottom:10px; font-size:0.82rem; color:{COLOR_SCHEME['muted']};">
                                Confidence Score
                            </div>
                            <div style="width:100%; height:18px; background:rgba(255,255,255,0.08);
                                        border-radius:9px; overflow:hidden; margin-bottom:6px;">
                                <div style="width:{conf_pct:.1f}%; height:100%; background:{accent};
                                            border-radius:9px; transition:width 0.5s ease;"></div>
                            </div>
                            <div style="font-size:1.4rem; font-weight:800; color:{accent};">
                                {conf_pct:.1f}%
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    if is_healthy:
                        st.success("🌿 The plant appears healthy! No disease detected.")
                    else:
                        st.warning(
                            "⚠️ Disease detected. Consult an agronomist for treatment recommendations."
                        )
                else:
                    # Showcase: all 14 plant species this model covers
                    st.markdown(
                        f"""
                        <div style="background:rgba(255,255,255,0.03); border:1px solid {COLOR_SCHEME['border']};
                                    border-radius:16px; padding:20px 22px; margin-bottom:16px;">
                            <div style="font-size:0.9rem; font-weight:600; color:{COLOR_SCHEME['title']};
                                        margin-bottom:14px;">
                                🌿 14 Plant Species This Model Covers
                            </div>
                            <div style="display:grid; grid-template-columns: repeat(2, 1fr); gap:8px;">
                        """,
                        unsafe_allow_html=True,
                    )
                    species_html = ""
                    for emoji, name, conditions in PLANT_SPECIES:
                        species_html += f"""
                        <div style="background:rgba(245,158,11,0.07); border:1px solid rgba(245,158,11,0.12);
                                    border-radius:10px; padding:10px 12px;
                                    display:flex; align-items:center; gap:10px;">
                            <div style="font-size:1.4rem;">{emoji}</div>
                            <div>
                                <div style="font-size:0.85rem; font-weight:600;
                                            color:{COLOR_SCHEME['title']};">{name}</div>
                                <div style="font-size:0.68rem; color:{COLOR_SCHEME['muted']};">{conditions}</div>
                            </div>
                        </div>"""
                    st.markdown(
                        species_html + "</div></div>",
                        unsafe_allow_html=True,
                    )

                    st.markdown(
                        f"""
                        <div style="text-align:center; padding:24px; border:2px dashed rgba(245,158,11,0.2);
                                    border-radius:16px; margin-top:8px;">
                            <div style="font-size:2rem; margin-bottom:8px;">👈</div>
                            <div style="color:{COLOR_SCHEME['muted']}; font-size:0.9rem;">
                                Upload a clear leaf image on the left<br>then click
                                <b style="color:{COLOR_SCHEME['amber']};">Analyze for Disease</b>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
        else:
            st.error(
                "Disease model not found. Run `python train_disease_model.py` to generate `disease_model.h5`."
            )
