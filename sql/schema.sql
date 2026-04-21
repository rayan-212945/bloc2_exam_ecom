CREATE TABLE IF NOT EXISTS fact_orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT,
    delivery_delay INTEGER,
    is_delayed INTEGER,
    has_incident INTEGER,
    incident_type TEXT,
    avg_rating REAL,
    bad_review INTEGER,
    rain_delivery INTEGER,
    temperature REAL,
    loyalty_score REAL,
    total_amount REAL,
    risk INTEGER
);