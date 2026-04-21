-- Vérifier les tables
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public';

-- Nombre de lignes
SELECT COUNT(*) FROM fact_orders;

-- Aperçu
SELECT * FROM fact_orders LIMIT 5;

-- Doublons
SELECT order_id, COUNT(*)
FROM fact_orders
GROUP BY order_id
HAVING COUNT(*) > 1;

-- Valeurs nulles importantes
SELECT COUNT(*) FROM fact_orders WHERE order_id IS NULL;
SELECT COUNT(*) FROM fact_orders WHERE customer_id IS NULL;

-- Distribution du risque
SELECT risk, COUNT(*)
FROM fact_orders
GROUP BY risk;

-- Retards moyens
SELECT AVG(delivery_delay) FROM fact_orders;

-- Risque par type d'incident
SELECT incident_type, AVG(risk)
FROM fact_orders
GROUP BY incident_type;

-- Impact météo
SELECT rain_delivery, AVG(risk)
FROM fact_orders
GROUP BY rain_delivery;