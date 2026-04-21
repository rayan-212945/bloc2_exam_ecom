"""
FICHIER : test_pipeline.py
OBJECTIF :
Tests simples pour le pipeline FastShip
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

RAW_PATH = os.path.join(PROJECT_DIR, "data", "raw")
PROCESSED_PATH = os.path.join(PROJECT_DIR, "data", "processed")

# === RAW FILES ===
def test_raw_files_exist():
    files = ["orders.csv", "customers.csv", "weather.csv", "reviews.jsonl", "incidents.json"]
    for f in files:
        assert os.path.exists(os.path.join(RAW_PATH, f)), f"Fichier manquant : {f}"

# === ORDERS ===
def test_orders_columns():
    df = pd.read_csv(os.path.join(RAW_PATH, "orders.csv"))
    cols = {"order_id", "customer_id", "order_date", "delivery_date", "status", "total_amount"}
    assert cols.issubset(df.columns)

# === CUSTOMERS ===
def test_customers_columns():
    df = pd.read_csv(os.path.join(RAW_PATH, "customers.csv"))
    cols = {"customer_id", "city", "loyalty_score"}
    assert cols.issubset(df.columns)

# === FINAL FILE ===
def test_fact_orders_exists():
    assert os.path.exists(os.path.join(PROCESSED_PATH, "fact_orders.csv"))

def test_fact_orders_columns():
    df = pd.read_csv(os.path.join(PROCESSED_PATH, "fact_orders.csv"))
    cols = {
        "order_id", "customer_id", "delivery_delay", "is_delayed",
        "has_incident", "avg_rating", "bad_review",
        "rain_delivery", "temperature", "loyalty_score",
        "total_amount", "risk"
    }
    assert cols.issubset(df.columns)

def test_fact_orders_no_duplicates():
    df = pd.read_csv(os.path.join(PROCESSED_PATH, "fact_orders.csv"))
    assert df.duplicated(subset=["order_id"]).sum() == 0

def test_risk_is_binary():
    df = pd.read_csv(os.path.join(PROCESSED_PATH, "fact_orders.csv"))
    assert set(df["risk"].dropna().unique()).issubset({0, 1})