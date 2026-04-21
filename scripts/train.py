"""
SCRIPT : train.py
OBJECTIF :
Entraîner un modèle simple sur fact_orders
"""

import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# === PATH ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

INPUT = os.path.join(PROJECT_DIR, "data", "processed", "fact_orders.csv")
MODEL = os.path.join(PROJECT_DIR, "models", "model.pkl")

os.makedirs(os.path.join(PROJECT_DIR, "models"), exist_ok=True)

# === LOAD ===
df = pd.read_csv(INPUT)

# === PREP ===
df = df.dropna(subset=["risk"])

y = df["risk"]
X = df.drop(columns=["risk", "order_id"])

for col in X.select_dtypes(include="object").columns:
    X[col] = LabelEncoder().fit_transform(X[col].astype(str))

# === SPLIT ===
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# === TRAIN ===
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# === EVAL ===
y_pred = model.predict(X_test)
print("Accuracy :", accuracy_score(y_test, y_pred))

# === SAVE ===
joblib.dump(model, MODEL)
print("✔ Modèle sauvegardé")