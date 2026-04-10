import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os

# --- 1. SETUP & DATA LOADING ---

file_path = 'dataset/Crop_recommendation.csv'
print(f"Looking for file at: {file_path}")

if not os.path.exists(file_path):
    print("\n❌ ERROR: File not found!")
    print("Make sure 'Crop_recommendation.csv' is inside 'dataset' folder.")
    print(f"Current working directory: {os.getcwd()}")
    exit()

data = pd.read_csv(file_path)
print("✅ File loaded successfully!")

# --- 2. DATA PREPARATION ---

X = data[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
y = data['label']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --- 3. TRAINING THE MODEL ---

print("\nTraining the Random Forest model... (Please wait)")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# --- 4. MODEL EVALUATION ---

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\n✅ Model Evaluation Results:")
print(f"Accuracy: {accuracy * 100:.2f}%")

print("\n📊 Classification Report:")
print(classification_report(y_test, y_pred))

print("\n📉 Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# --- 5. SAVE THE MODEL ---

joblib.dump(model, 'crop_app_model.pkl')
print("\n✅ Model saved as 'crop_app_model.pkl'")