import os
import joblib
import pandas as pd

# Load Model
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(
    BASE_DIR,
    "models",
    "crop_prediction_model.pkl"
)

model = joblib.load(model_path)

print("Model Loaded Successfully!")

# Sample Input
sample = pd.DataFrame({
    "Crop": [0],
    "State": [11],
    "Cultivation_A2FL": [15000],
    "Cultivation_C2": [25000],
    "Production_C2": [2000]
})

# Prediction
prediction = model.predict(sample)

print("Predicted Yield:", prediction[0])