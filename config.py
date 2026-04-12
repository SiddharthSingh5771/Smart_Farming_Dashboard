# config.py
# Configuration file for Smart Farming Dashboard
#
# Setup:
#   1. Copy .env.example to .env
#   2. Fill in your OpenWeatherMap API key in .env
#   3. Run: streamlit run app.py

import os
import logging

# Try to load from .env file using python-dotenv
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    logging.warning("python-dotenv not installed. Falling back to system environment variables.")

# ===========================================
# WEATHER API CONFIGURATION
# ===========================================
# API key is loaded from the .env file - NEVER hardcode keys here
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")

# ===========================================
# DEFAULT FARM LOCATION
# ===========================================
DEFAULT_CITY = os.getenv("DEFAULT_CITY", "Udaipur")
try:
    DEFAULT_LATITUDE = float(os.getenv("DEFAULT_LATITUDE", "24.5854"))
    DEFAULT_LONGITUDE = float(os.getenv("DEFAULT_LONGITUDE", "73.7125"))
except ValueError:
    logging.warning("Invalid DEFAULT_LATITUDE or DEFAULT_LONGITUDE in .env — using Udaipur defaults.")
    DEFAULT_LATITUDE = 24.5854
    DEFAULT_LONGITUDE = 73.7125

# ===========================================
# APP SETTINGS
# ===========================================
APP_NAME = "Smart Farming Dashboard"
VERSION = "1.0"
REFRESH_INTERVAL = 300  # Weather refresh interval in seconds (5 minutes)

# ===========================================
# ML MODEL METADATA
# These values are updated after training runs.
# ===========================================
CROP_MODEL_ACCURACY = 99.09       # % accuracy on test set
DISEASE_MODEL_ACCURACY = 87.50    # % accuracy on validation set
CROP_MODEL_CLASSES = 22           # Number of crop types predicted
DISEASE_MODEL_CLASSES = 38        # Number of disease classes detected
CROP_DATASET_SIZE = 2200          # Training samples
DISEASE_DATASET_SIZE = 43444      # Training images
