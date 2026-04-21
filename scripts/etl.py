import os
import json
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "data", "raw")
OUT = os.path.join(BASE, "data", "processed")
os.makedirs(OUT, exist_ok=True)


# ======================
# LOAD
# ======================

def load_csv(f): return pd.read_csv(os.path.join(RAW, f))
def load_json(f): return pd.DataFrame(json.load(open(os.path.join(RAW, f))))
def load_jsonl(f): return pd.DataFrame([json.loads(l) for l in open(os.path.join(RAW, f))])


# ======================
# CLEAN
# ======================

def clean_orders(df):
    df = df.drop_duplicates("order_id")
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["delivery_date"] = pd.to_datetime(df["delivery_date"], errors="coerce")
    df["total_amount"] = pd.to_numeric(df["total_amount"], errors="coerce")

    df = df.dropna(subset=["order_id","customer_id","order_date","delivery_date"])
    df["status"] = df["status"].str.strip().str.lower()
    df = df[df["status"].isin(["delivered","delayed"])]

    df["delivery_delay"] = (df["delivery_date"] - df["order_date"]).dt.days.clip(lower=0)
    df["is_delayed"] = (df["status"] == "delayed").astype(int)
    return df


def clean_customers(df):
    df = df.drop_duplicates("customer_id")
    df["loyalty_score"] = pd.to_numeric(df["loyalty_score"], errors="coerce").fillna(0)
    df["city"] = df["city"].str.strip().str.lower()
    return df


def clean_reviews(df):
    df = df.drop_duplicates()
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df = df[(df["rating"] >= 1) & (df["rating"] <= 5)]
    df["bad_review"] = (df["rating"] < 3).astype(int)
    return df


def clean_weather(df):
    df = df.drop_duplicates(["date","city"])
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["city"] = df["city"].str.strip().str.lower()
    df["rain"] = pd.to_numeric(df["rain"], errors="coerce").fillna(0)
    df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")
    return df


def clean_incidents(df):
    df = df.drop_duplicates()
    df["incident_type"] = df["incident_type"].str.strip().str.lower()
    return df


# ======================
# BUILD
# ======================

def build_fact(orders, customers, reviews, incidents, weather):

    rev = reviews.groupby("order_id", as_index=False).agg(
        avg_rating=("rating","mean"),
        bad_review=("bad_review","max")
    )

    inc = incidents.groupby("order_id", as_index=False).agg(
        has_incident=("incident_type", lambda x: 1)
    )

    orders["date_key"] = pd.to_datetime(orders["delivery_date"]).dt.normalize()
    weather["date_key"] = pd.to_datetime(weather["date"]).dt.normalize()

    df = orders.merge(customers[["customer_id","city","loyalty_score"]], on="customer_id", how="left")
    df = df.merge(rev, on="order_id", how="left")
    df = df.merge(inc, on="order_id", how="left")
    df = df.merge(weather[["date_key","city","rain","temperature"]],
                  on=["date_key","city"], how="left")

    # fill
    df = df.fillna({
        "avg_rating":0,
        "bad_review":0,
        "has_incident":0,
        "rain":0,
        "temperature":0,
        "loyalty_score":0
    })

    # target
    df["risk"] = ((df["has_incident"]==1) | (df["bad_review"]==1)).astype(int)

    return df[[
        "order_id","customer_id","delivery_delay","is_delayed",
        "avg_rating","bad_review","has_incident",
        "rain","temperature","loyalty_score","total_amount","risk"
    ]]


# ======================
# RUN
# ======================

def run():
    orders = clean_orders(load_csv("orders.csv"))
    customers = clean_customers(load_csv("customers.csv"))
    weather = clean_weather(load_csv("weather.csv"))
    reviews = clean_reviews(load_jsonl("reviews.jsonl"))
    incidents = clean_incidents(load_json("incidents.json"))

    fact = build_fact(orders, customers, reviews, incidents, weather)

    fact.to_csv(os.path.join(OUT, "fact_orders.csv"), index=False)

    print("OK ETL")
    print(fact.head())


if __name__ == "__main__":
    run()