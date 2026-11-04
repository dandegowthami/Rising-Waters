"""
Rising Waters - Model Training
Dataset: Flood Prediction Dataset (Kaggle) - 50,000 regions, 20 rainfall and
environmental risk factors (scored 0-10) and a FloodProbability value.

Steps: load -> clean -> create Flood label -> split -> train 4 models ->
compare with classification metrics -> save best model for the Flask backend.
Run:  python ml/train_model.py   (from any folder)
"""
import json
import os
import numpy as np
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             roc_auc_score, confusion_matrix, classification_report)
from xgboost import XGBClassifier

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "data", "flood.csv")
MODEL_DIR = os.path.join(ROOT, "backend", "model")
os.makedirs(MODEL_DIR, exist_ok=True)

# 1. Load data
df = pd.read_csv(DATA_PATH)
FEATURES = [c for c in df.columns if c != "FloodProbability"]
print("Dataset shape:", df.shape)

# 2. Clean data
df = df.dropna().drop_duplicates()
df[FEATURES] = df[FEATURES].clip(0, 10)          # factors are scored 0-10; cap rare outliers (1.4% of values)

# 3. Create the classification target: Flood (1) if FloodProbability >= 0.5, else No Flood (0)
df["Flood"] = (df["FloodProbability"] >= 0.5).astype(int)
print("Class balance:\n", df["Flood"].value_counts())

X = df[FEATURES].values
y = df["Flood"].values
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

# 4. Train & compare models (each inside a pipeline with scaling)
models = {
    "Decision Tree": DecisionTreeClassifier(max_depth=10, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=150, max_depth=16,
                                            random_state=42, n_jobs=-1),
    "KNN": KNeighborsClassifier(n_neighbors=25),
    "XGBoost": XGBClassifier(n_estimators=400, max_depth=3, learning_rate=0.1,
                             eval_metric="logloss", random_state=42),
}

results, pipelines = [], {}
for name, model in models.items():
    pipe = Pipeline([("scaler", StandardScaler()), ("model", model)])
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    prob = pipe.predict_proba(X_test)[:, 1]
    cv = cross_val_score(pipe, X_train, y_train, cv=5).mean()
    pipelines[name] = pipe
    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, pred),
        "Precision": precision_score(y_test, pred),
        "Recall": recall_score(y_test, pred),
        "F1": f1_score(y_test, pred),
        "ROC-AUC": roc_auc_score(y_test, prob),
        "CV Accuracy": cv,
    })
    print(f"Trained {name}")

results_df = pd.DataFrame(results).sort_values("F1", ascending=False).round(4)
print("\nModel comparison:")
print(results_df.to_string(index=False))

# 5. Save the best model
best_name = results_df.iloc[0]["Model"]
best = pipelines[best_name]
best_pred = best.predict(X_test)
print(f"\nBest model: {best_name}")
print("Confusion matrix:\n", confusion_matrix(y_test, best_pred))
print(classification_report(y_test, best_pred, target_names=["No Flood", "Flood"]))

joblib.dump(best, f"{MODEL_DIR}/flood_model.pkl")
results_df.to_csv(f"{MODEL_DIR}/model_comparison.csv", index=False)
with open(f"{MODEL_DIR}/model_info.json", "w") as f:
    json.dump({"model": best_name, "features": FEATURES,
               "accuracy": float(results_df.iloc[0]["Accuracy"]),
               "f1": float(results_df.iloc[0]["F1"])}, f, indent=2)
print(f"Saved {MODEL_DIR}/flood_model.pkl and model_info.json")
