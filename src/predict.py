# src/predict.py
import joblib
import pandas as pd

MODEL_PATH = "outputs/fake_news_model.pkl"

def predict_claim(features: dict) -> str:
    """Predict Fake/Real based on extracted features."""
    model = joblib.load(MODEL_PATH)
    df = pd.DataFrame([features])
    pred = model.predict(df)[0]
    return pred
