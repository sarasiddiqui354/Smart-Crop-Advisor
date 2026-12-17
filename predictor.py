import json
import joblib
import numpy as np
import pandas as pd
from tensorflow import keras

clf_model = keras.models.load_model("clf_model.keras")
reg_model = keras.models.load_model("reg_model.keras")
clf_scaler = joblib.load("clf_scaler.pkl")
reg_scaler = joblib.load("reg_scaler.pkl")
y_scaler = joblib.load("y_scaler.pkl")
meta = json.load(open("meta.json"))
CROPS = meta["classes"]

def recommend_crop(N, P, K, temperature, humidity, ph, rainfall, top_k=5):
    """Return the top_k crops with their probabilities."""
    row = pd.DataFrame([[N, P, K, temperature, humidity, ph, rainfall]], columns=meta["clf_features"])
    probs = clf_model.predict(clf_scaler.transform(row), verbose=0)[0]
    order = np.argsort(probs)[::-1][:top_k]
    return {CROPS[i]: float(probs[i]) for i in order}

def predict_rainfall(crop, N, P, K, temperature, humidity, ph):
    """Estimate rainfall (mm) for a crop and growing conditions."""
    row = {"N": N, "P": P, "K": K, "temperature": temperature, "humidity": humidity, "ph": ph}
    for c in CROPS:
        row["crop_" + c] = 1.0 if c == crop else 0.0
    X = pd.DataFrame([row])[meta["reg_features"]]
    z = reg_model.predict(reg_scaler.transform(X), verbose=0).ravel()
    return float(y_scaler.inverse_transform(z.reshape(-1, 1))[0, 0])
