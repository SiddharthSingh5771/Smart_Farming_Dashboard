# pages/plantation.py
# Plantation Page - Crop recommendation and disease detection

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
    card_start,
    card_end,
    empty_state,
    result_display
)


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
    Includes overview, ML-based crop recommendation, and disease detection.
    """
    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Plantation", "Crop & Disease Management")
    spacer(10)

    # -------------------------------------------------------------------------
    # TAB NAVIGATION
    # -------------------------------------------------------------------------
    tabs = st.tabs(["Overview", "🌿 Crop Recommendation", "🦠 Disease Detection"])

    # -------------------------------------------------------------------------
    # TAB 1: OVERVIEW
    # -------------------------------------------------------------------------
    with tabs[0]:
        k1, k2, k3, k4 = st.columns(4, gap="large")

        with k1:
            kpi_card(
                "Total Cultivated Area",
                "450 Hectares",
                "▲ +12%",
                "green",
                ""
            )

        with k2:
            kpi_card(
                "Active Crops",
                "12 Types",
                "Diverse portfolio",
                "green",
                ""
            )

        with k3:
            kpi_card(
                "Harvest in Progress",
                "3 Fields",
                "On schedule",
                "amber",
                ""
            )

        with k4:
            kpi_card(
                "Soil Health Score",
                "7.8/10",
                "Good",
                "green",
                ""
            )

        spacer(24)

        # Plantation Overview Content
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
            unsafe_allow_html=True
        )

    # -------------------------------------------------------------------------
    # TAB 2: CROP RECOMMENDATION
    # -------------------------------------------------------------------------
    with tabs[1]:
        crop_model, _ = load_ml_models()

        if crop_model:
            c1, c2 = st.columns([1, 2], gap="large")

            # Input form
            with c1:
                card_start("Soil & Climate Data", "🌱")

                N = st.number_input("Nitrogen (N)", 0, 140, 50)
                P = st.number_input("Phosphorus (P)", 5, 145, 50)
                K = st.number_input("Potassium (K)", 5, 205, 50)
                temp = st.number_input("Temperature (°C)", 8.0, 45.0, 25.0)
                humidity = st.number_input("Humidity (%)", 14.0, 100.0, 70.0)
                ph = st.number_input("pH Level", 3.0, 10.0, 6.5)
                rain = st.number_input("Rainfall (mm)", 20.0, 300.0, 100.0)

                if st.button("🌱 Recommend Crop", use_container_width=True):
                    features = np.array([[N, P, K, temp, humidity, ph, rain]])
                    st.session_state['crop_result'] = crop_model.predict(features)[0]

                card_end()

            # Result display
            with c2:
                st.markdown(
                    "<div class='card' style='display:flex; align-items:center; "
                    "justify-content:center; min-height:400px;'>",
                    unsafe_allow_html=True
                )

                if 'crop_result' in st.session_state:
                    result_display(
                        "Best Crop",
                        st.session_state['crop_result'].capitalize(),
                        "High Yield Expected",
                        "b-green"
                    )
                else:
                    empty_state("🌿", "Enter soil parameters and click Recommend")

                st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.error("Crop model not found. Ensure 'crop_app_model.pkl' exists.")

    # -------------------------------------------------------------------------
    # TAB 3: DISEASE DETECTION
    # -------------------------------------------------------------------------
    with tabs[2]:
        _, disease_model = load_ml_models()

        if disease_model:
            c1, c2 = st.columns([1, 1], gap="large")

            # Upload form
            with c1:
                card_start("Upload Plant Leaf", "📷")

                uploaded_file = st.file_uploader(
                    "Choose image...",
                    type=["jpg", "png", "jpeg"]
                )

                if uploaded_file:
                    image = Image.open(uploaded_file)
                    st.image(image, caption='Uploaded', use_container_width=True)

                    if st.button("🦠 Analyze", use_container_width=True):
                        # Preprocess image
                        img = image.resize((224, 224))
                        img_array = np.array(img)

                        # Handle RGBA images
                        if img_array.shape[-1] == 4:
                            img_array = img_array[..., :3]

                        img_array = np.expand_dims(img_array / 255.0, axis=0)

                        # Make prediction
                        predictions = disease_model.predict(img_array)
                        st.session_state['disease_result'] = {
                            "class": DISEASE_CLASSES[np.argmax(predictions)],
                            "conf": np.max(predictions)
                        }

                card_end()

            # Result display
            with c2:
                st.markdown(
                    "<div class='card' style='min-height:400px; display:flex; "
                    "align-items:center; justify-content:center;'>",
                    unsafe_allow_html=True
                )

                if 'disease_result' in st.session_state:
                    res = st.session_state['disease_result']
                    name = res['class'].replace("___", " - ").replace("_", " ")
                    is_healthy = "healthy" in name.lower()
                    color = COLOR_SCHEME['green'] if is_healthy else COLOR_SCHEME['red']
                    icon = "✅" if is_healthy else "⚠️"

                    st.markdown(
                        f"""
                        <div style="text-align:center;">
                            <div style="font-size:3rem; font-weight:900; color:{color};">
                                {icon} {name}
                            </div>
                            <div style="color:{COLOR_SCHEME['muted']}">
                                Confidence: {res['conf']*100:.1f}%
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                else:
                    empty_state("🔍", "Upload leaf image and click Analyze")

                st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.error("Disease model not found. Ensure 'disease_model.h5' exists.")