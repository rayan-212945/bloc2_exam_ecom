"""
SCRIPT : db.py
OBJECTIF :
Créer les tables pour le pipeline FastShip
"""

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

# === CONFIG ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BASE_DIR)

load_dotenv(os.path.join(PROJECT_DIR, ".env"))
engine = create_engine(os.getenv("DATABASE_URL"))

Base = declarative_base()

# === TABLE PRINCIPALE ===
class FactOrders(Base):
    __tablename__ = "fact_orders"

    order_id = Column(String, primary_key=True)
    customer_id = Column(String)
    delivery_delay = Column(Integer)
    is_delayed = Column(Integer)
    has_incident = Column(Integer)
    incident_type = Column(String)
    avg_rating = Column(Float)
    bad_review = Column(Integer)
    rain_delivery = Column(Integer)
    temperature = Column(Float)
    loyalty_score = Column(Float)
    total_amount = Column(Float)
    risk = Column(Integer)

# === CREATE ===
def create_tables():
    Base.metadata.create_all(engine)
    print("✔ Tables créées")

if __name__ == "__main__":
    create_tables()