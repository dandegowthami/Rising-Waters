"""
Rising Waters - Flask backend (REST API)
Run:  python app.py   ->  http://127.0.0.1:5000
The React frontend calls /api/factors, /api/model and /api/predict.
"""
import json
import os
import sys
import numpy as np
import pandas as pd
import joblib
from flask import Flask, jsonify, request

from factors import FACTORS, GROUPS, FLOOD_MESSAGE, NO_FLOOD_MESSAGE

app = Flask(__name__)

MODEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model")

# Load the trained model. It must be trained on this computer first,
# because model files only load with the same library versions that saved them.
try:
    model = joblib.load(os.path.join(MODEL_DIR, "flood_model.pkl"))
    with open(os.path.join(MODEL_DIR, "model_info.json")) as f:
        INFO = json.load(f)
    COMPARISON = pd.read_csv(os.path.join(MODEL_DIR, "model_comparison.csv")).to_dict(orient="records")
except Exception as e:
    sys.exit(f"Could not load the model ({e}).\n"
             "Train it first from the project folder:  python ml/train_model.py")
FEATURES = INFO["features"]                      # exact column order used in training


@app.get("/api/factors")
def factors():
    """Factor list for building the form."""
    return jsonify({
        "groups": GROUPS,
        "factors": [{"key": k, "label": label, "group": group}
                    for k, (label, group, _) in FACTORS.items()],
    })


@app.get("/api/model")
def model_info():
    """Best model name and comparison of all four models."""
    return jsonify({"best": INFO["model"], "comparison": COMPARISON})


@app.post("/api/predict")
def predict():
    data = request.get_json(silent=True) or {}

    # Validate: every factor must be a number from 0 to 10
    values, missing = [], []
    for key in FEATURES:
        try:
            v = float(data[key])
            if not 0 <= v <= 10:
                raise ValueError
            values.append(v)
        except (KeyError, TypeError, ValueError):
            missing.append(FACTORS[key][0])
    if missing:
        return jsonify({"error": "Enter a value from 0 to 10 for: " + ", ".join(missing)}), 400

    X = np.array([values])
    prediction = int(model.predict(X)[0])
    probability = round(float(model.predict_proba(X)[0][1]) * 100, 1)

    return jsonify({
        "prediction": prediction,
        "label": "Flood" if prediction == 1 else "No Flood",
        "probability": probability,
        "message": FLOOD_MESSAGE if prediction == 1 else NO_FLOOD_MESSAGE,
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
