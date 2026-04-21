# 🚚 Projet E2 — Pipeline Data Engineering & Machine Learning (FastShip)

## 🧠 Contexte métier

FastShip est une entreprise de livraison e-commerce souhaitant améliorer la qualité de son service client.

L’objectif métier est de **détecter les commandes à risque** afin de :
- anticiper les retards de livraison ;
- identifier les incidents logistiques ;
- améliorer la satisfaction client ;
- réduire les avis négatifs.

Pour cela, l’entreprise exploite plusieurs sources de données :
- commandes (`orders.csv`)
- clients (`customers.csv`)
- incidents (`incidents.json`)
- avis clients (`reviews.jsonl`)
- météo (`weather.csv`)

👉 Le projet vise à construire un pipeline complet permettant de :
- centraliser ces données ;
- les transformer ;
- créer une table analytique `fact_orders` ;
- prédire un indicateur de risque (`risk`) via un modèle de Machine Learning.

---

## 📦 Architecture du projet

```
bloc2_exam_ecom/
├── README.md
├── data
│ ├── processed
│ │ ├── customers.csv
│ │ ├── delay_vs_amount.png
│ │ ├── fact_orders.csv
│ │ ├── incidents.csv
│ │ ├── orders.csv
│ │ ├── quality_checks.csv
│ │ ├── reviews.csv
│ │ ├── risk_by_incident.png
│ │ ├── risk_distribution.png
│ │ └── weather.csv
│ └── raw
│ ├── customers.csv
│ ├── incidents.json
│ ├── orders.csv
│ ├── reviews.jsonl
│ └── weather.csv
├── docker-compose.yml
├── logs
│ └── etl.log
├── models
│ └── model.pkl
├── scripts
│ ├── db.py
│ ├── etl.py
│ ├── ingest.py
│ ├── ingest_db.py
│ ├── train.py
│ └── visualize.py
├── sql
│ ├── queries.sql
│ └── schema.sql
└── tests
└── test_pipeline.py

```

---

## ⚙️ Pipeline de traitement

### 1. Ingestion (`ingest.py`)
- Lecture des fichiers CSV / JSON / JSONL
- Vérification des données
- Export en zone `processed`

---

### 2. ETL (`etl.py`)
- Nettoyage des données
- Jointures :
  - commandes + clients
  - commandes + avis
  - commandes + incidents
  - commandes + météo
- Création de la table finale `fact_orders`

👉 Variable cible :
risk = 1 si incident OU mauvais avis


---

### 3. Machine Learning (`train.py`)
- Modèle : RandomForest
- Encodage des variables
- Split train/test
- Entraînement + évaluation

---

### 4. Visualisation (`visualize.py`)
- Distribution du risque
- Analyse retard vs montant
- Analyse des incidents

---

### 5. Base de données (`db.py`, `ingest_db.py`)
- PostgreSQL via Docker
- Insertion de `fact_orders`

---

### 6. Tests (`pytest`)
- Vérification des fichiers
- Vérification des colonnes
- Vérification du dataset final

---

## ▶️ Exécution

### Activer l’environnement

source .venv/bin/activate

### Lancer le pipeline

python scripts/ingest.py
python scripts/etl.py
python scripts/train.py
python scripts/visualize.py
python scripts/ingest_db.py
pytest -v


### Lancer la base

docker compose up -d


---

## 📊 Résultats

- `fact_orders.csv` créé
- Modèle sauvegardé (`model.pkl`)
- Visualisations générées
- Données stockées en PostgreSQL

---

## ⚠️ Limites

- dataset simple
- règle métier simplifiée
- peu de features avancées
- modèle baseline

---

## 🚀 Améliorations

- enrichir les données (logistique, trafic)
- améliorer la cible
- tester d'autres modèles
- déployer API / dashboard

---

## ✅ Conclusion

Ce projet met en place un pipeline complet permettant :
- ingestion multi-sources
- transformation fiable
- création d’une table analytique
- première prédiction de risque

👉 Base solide pour un système réel de monitoring logistique.