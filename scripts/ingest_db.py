"""
SCRIPT : ingest_db.py
OBJECTIF :
Charger fact_orders.csv dans PostgreSQL
"""

import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# === CONFIG ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)
PROCESSED_PATH = os.path.join(PROJECT_DIR, "data", "processed")

load_dotenv(os.path.join(PROJECT_DIR, ".env"))
engine = create_engine(os.getenv("DATABASE_URL"))

# === RUN ===
def run():
    print("=== INGESTION DB ===")

    df = pd.read_csv(os.path.join(PROCESSED_PATH, "fact_orders.csv"))
    df = df.drop_duplicates(subset=["order_id"])

    print("fact_orders shape :", df.shape)

    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE fact_orders;"))

    df.to_sql("fact_orders", engine, if_exists="append", index=False)

    print("✔ fact_orders insérée dans PostgreSQL")

if __name__ == "__main__":
    run()