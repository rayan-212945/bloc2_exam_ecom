"""
SCRIPT : ingest.py
OBJECTIF :
Charger les fichiers raw et les sauvegarder dans processed
"""

import os
import json
import pandas as pd

# === CONFIG ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

RAW_PATH = os.path.join(PROJECT_DIR, "data", "raw")
PROCESSED_PATH = os.path.join(PROJECT_DIR, "data", "processed")
LOG_PATH = os.path.join(PROJECT_DIR, "logs", "ingest.log")

os.makedirs(PROCESSED_PATH, exist_ok=True)
os.makedirs(os.path.join(PROJECT_DIR, "logs"), exist_ok=True)

# === LOADERS ===
def load_csv(name):
    try:
        df = pd.read_csv(os.path.join(RAW_PATH, name))
        print(f"[OK] CSV : {name}")
        return df
    except Exception as e:
        log_error(f"CSV {name} : {e}")
        return None

def load_json(name):
    try:
        with open(os.path.join(RAW_PATH, name), "r", encoding="utf-8") as f:
            df = pd.DataFrame(json.load(f))
        print(f"[OK] JSON : {name}")
        return df
    except Exception as e:
        log_error(f"JSON {name} : {e}")
        return None

def load_jsonl(name):
    try:
        rows = [json.loads(line) for line in open(os.path.join(RAW_PATH, name), "r", encoding="utf-8")]
        df = pd.DataFrame(rows)
        print(f"[OK] JSONL : {name}")
        return df
    except Exception as e:
        log_error(f"JSONL {name} : {e}")
        return None

def log_error(msg):
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(msg + "\n")

def check(df, name):
    if df is None:
        print(f"[ERREUR] {name}")
        return
    print(f"[CHECK] {name} -> lignes={df.shape[0]}, colonnes={df.shape[1]}")
    print(df.columns.tolist())

# === RUN ===
def run_ingestion():
    orders = load_csv("orders.csv")
    customers = load_csv("customers.csv")
    weather = load_csv("weather.csv")
    incidents = load_json("incidents.json")
    reviews = load_jsonl("reviews.jsonl")

    datasets = {
        "orders": orders,
        "customers": customers,
        "weather": weather,
        "incidents": incidents,
        "reviews": reviews
    }

    for name, df in datasets.items():
        check(df, name)
        if df is not None:
            df.to_csv(os.path.join(PROCESSED_PATH, f"{name}.csv"), index=False)

    print("✔ Ingestion terminée")

if __name__ == "__main__":
    run_ingestion()