import os
import pandas as pd
import matplotlib.pyplot as plt

# === PATH ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

INPUT = os.path.join(PROJECT_DIR, "data", "processed", "fact_orders.csv")
OUTPUT = os.path.join(PROJECT_DIR, "data", "processed")

os.makedirs(OUTPUT, exist_ok=True)

def run_visualization():
    df = pd.read_csv(INPUT)

    print("=== VISUALISATION ===")

    # 1. Distribution du risque
    df["risk"].value_counts().plot(kind="bar")
    plt.title("Distribution risk")
    plt.savefig(os.path.join(OUTPUT, "risk_distribution.png"))
    plt.clf()

    # 2. Delay vs montant
    plt.scatter(df["delivery_delay"], df["total_amount"])
    plt.title("Delay vs Amount")
    plt.xlabel("Delay")
    plt.ylabel("Amount")
    plt.savefig(os.path.join(OUTPUT, "delay_vs_amount.png"))
    plt.clf()

    # 3. Moyenne risk par incident
    df.groupby("incident_type")["risk"].mean().sort_values().plot(kind="barh")
    plt.title("Risk par type incident")
    plt.savefig(os.path.join(OUTPUT, "risk_by_incident.png"))
    plt.clf()

    print("✔ Graphs générés")

if __name__ == "__main__":
    run_visualization()