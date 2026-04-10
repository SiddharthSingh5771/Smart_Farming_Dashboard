# 🌿 Smart Farming Dashboard

> An AI-powered precision agriculture platform that integrates real-time weather data, machine learning crop recommendations, and deep learning plant disease detection — all in a single, unified dashboard.

**Final Year B.Tech Project** | Computer Science & Engineering  

---

## 📸 Screenshots

> *(Run the app and take screenshots to add here)*

---

## 🎯 Problem Statement

Farmers face three critical challenges every season: **what to plant**, **how to protect their crops from disease**, and **how to manage farm operations efficiently**. Traditional methods rely on experience and guesswork. This project replaces guesswork with data — using AI models trained on real agricultural datasets to give actionable, science-backed recommendations.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🌤️ Real-Time Weather | Live weather data via OpenWeatherMap API with farming-specific advisories |
| 🌱 Crop Recommendation | RandomForest ML model — **99.09% accuracy** — recommends the best crop from 22 types based on soil & climate |
| 🦠 Disease Detection | MobileNetV2 deep learning model — **87.5% accuracy** — detects 38 plant diseases from leaf images |
| 📊 Farm Dashboard | KPI cards, yield analysis charts, field health heatmaps, seed stock tracking |
| 💰 Finance Tracker | Revenue, expenses, profit margin, and monthly cash flow visualization |
| 🐄 Livestock Management | Animal health, feed stock, and population tracking |
| 👷 Worker Management | Staff roles, attendance, and task assignment |
| 🚜 Equipment Tracking | Fleet status, fuel levels, and maintenance scheduling |
| 🔔 Notifications & Reports | Alert center and analytics reporting |

---

## 🧠 Machine Learning Models

### 1. Crop Recommendation Model
| Property | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Training Accuracy | **99.09%** |
| Dataset | Crop Recommendation Dataset (Kaggle) |
| Training Samples | 2,200 records |
| Input Features | Nitrogen, Phosphorus, Potassium, Temperature, Humidity, pH, Rainfall |
| Output Classes | 22 crop types (Rice, Wheat, Maize, Jute, Coffee, Cotton, etc.) |
| Model File | `crop_app_model.pkl` (3.5 MB) |

### 2. Plant Disease Detection Model
| Property | Value |
|---|---|
| Architecture | MobileNetV2 (Transfer Learning) |
| Validation Accuracy | **87.5%** |
| Dataset | PlantVillage Dataset |
| Training Images | 43,444 leaf images |
| Input Size | 224 × 224 pixels |
| Output Classes | 38 disease categories across 14 plant species |
| Model File | `disease_model.h5` (12 MB) |

---

## 🛠️ Tech Stack

**Frontend / UI**
- [Streamlit](https://streamlit.io/) — Python-native web framework
- [Plotly](https://plotly.com/) — Interactive charts and visualizations
- [Bootstrap Icons](https://icons.getbootstrap.com/) — Icon library

**Machine Learning**
- [scikit-learn](https://scikit-learn.org/) — RandomForest crop recommendation
- [TensorFlow / Keras](https://www.tensorflow.org/) — MobileNetV2 disease detection

**Data & APIs**
- [OpenWeatherMap API](https://openweathermap.org/api) — Real-time weather + 5-day forecast
- [Pandas](https://pandas.pydata.org/) — Data manipulation
- [NumPy](https://numpy.org/) — Numerical computing

**Datasets**
- [Crop Recommendation Dataset](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset) — Kaggle
- [PlantVillage Dataset](https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset) — Kaggle

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- pip package manager

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/your-username/smart-farming-dashboard.git
cd smart-farming-dashboard
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Configure environment variables**
```bash
cp .env.example .env
```
Open `.env` and add your [OpenWeatherMap API key](https://openweathermap.org/api) (free tier works):
```
OPENWEATHER_API_KEY=your_api_key_here
```

**4. Add model files**

The ML model files are not included in this repository due to their size. Download or train them:

- `crop_app_model.pkl` — Run `python train_crop_model.py` to generate
- `disease_model.h5` — Run `python train_disease_model.py` to generate (requires PlantVillage dataset)

**5. Run the application**
```bash
streamlit run app.py
```

The dashboard will open at `http://localhost:8501`

---

## 📁 Project Structure

```
smart-farming-dashboard/
├── app.py                    # Main application entry point & routing
├── components.py             # Reusable UI component library
├── config.py                 # App configuration (loads from .env)
├── weather_service.py        # OpenWeatherMap API integration & farming advisor
├── train_crop_model.py       # Script to train RandomForest crop model
├── train_disease_model.py    # Script to train MobileNetV2 disease model
├── requirements.txt          # Python dependencies (pinned versions)
├── .env.example              # Template for environment variables
├── .gitignore                # Git ignore rules
├── logo.png                  # Application logo
│
├── pages/                    # Dashboard page modules
│   ├── __init__.py
│   ├── dashboard.py          # Main KPI dashboard
│   ├── plantation.py         # Crop recommendation + disease detection
│   ├── finance.py            # Financial overview
│   ├── livestock.py          # Animal management
│   ├── workers.py            # Staff management
│   ├── equipments.py         # Equipment & machinery
│   ├── messages.py           # Communication center
│   ├── notifications.py      # Alerts & updates
│   ├── reports.py            # Analytics reports
│   └── about.py              # Project info & model metrics
│
└── Dataset/                  # (Not tracked in git — download separately)
    ├── Crop_recommendation.csv
    └── PlantVillage/train/
```

---

## 🌍 Supported Locations

The dashboard supports 25+ Indian cities for weather data, including:
Udaipur, Mumbai, Delhi, Bangalore, Hyderabad, Chennai, Kolkata, Jaipur, Ahmedabad, Pune, and more.

---

## 📊 Model Training

### Retrain Crop Model
```bash
python train_crop_model.py
```
Requires `Dataset/Crop_recommendation.csv`

### Retrain Disease Model
```bash
python train_disease_model.py
```
Requires `Dataset/PlantVillage/train/` with 38 class folders

---

## 🔐 Security Notes

- API keys are loaded from `.env` — never hardcoded in source files
- The `.env` file is excluded from version control via `.gitignore`
- Always use `.env.example` as a template when sharing the project

---

## 📄 License

This project was developed as a Final Year B.Tech project and is intended for academic evaluation.

---

## 🙏 Acknowledgements

- [PlantVillage Dataset](https://plantvillage.psu.edu/) — Penn State University
- [Kaggle Crop Recommendation Dataset](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset) — Atharva Ingle
- [OpenWeatherMap](https://openweathermap.org/) — Free weather API
- [Streamlit Community](https://discuss.streamlit.io/) — Framework support
