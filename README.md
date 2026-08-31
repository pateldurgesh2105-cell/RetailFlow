# RetailFlow

RetailFlow is an end-to-end data engineering project designed to process, validate, transform, and analyze retail transaction data.
The project demonstrates how raw retail data can be converted into reliable, analysis-ready datasets using Python, SQL, PostgreSQL, and workflow orchestration. It also includes an interactive Streamlit dashboard for monitoring key business metrics.

## 🚀 Live Dashboard

[Open RetailFlow Dashboard](https://retailflow-bhdabjpwcznmwdf3uuuwko.streamlit.app/)# RetailFlow — E-commerce Data Engineering Pipeline

## Business Problem
An e-commerce company receives customer, product, order, payment, and return data. The platform must validate, transform, incrementally load, and expose reliable analytics data.

## Architecture

```text
CSV / Source Data
       |
       v
   Python Extract
       |
       v
 Data Validation
       |
       v
 Transform / Incremental Logic
       |
       v
 PostgreSQL
       |
       +--> Analytics SQL
       |
   Apache Airflow
   (orchestration)
```

## Technology
- Python
- Pandas
- PostgreSQL
- SQL
- Apache Airflow
- Docker
- pytest

## Key Engineering Features
- Schema and business-rule validation
- Duplicate detection
- Rejected-record handling
- Incremental loading using an order timestamp watermark
- Idempotent fact loading
- Star-schema-inspired analytical tables
- SQL indexes
- Airflow orchestration and retries
- Automated tests
- Structured logging

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate

pip install -r requirements.txt
python src/generate_data.py
python src/pipeline.py
pytest -q
```

For PostgreSQL/Airflow with Docker:

```bash
docker compose up -d postgres
docker compose run --rm airflow-init
docker compose up -d airflow-webserver airflow-scheduler
```

Airflow UI: `http://localhost:8080`

The local Python pipeline can also run against SQLite for a lightweight demonstration when PostgreSQL is not available.

## Analytics
See `sql/analytics.sql` for:
- daily revenue
- monthly revenue
- top products
- category revenue
- repeat customers
- average order value
- return rate
- payment status

## Project limitations
This is a portfolio-scale implementation. It is not presented as a production enterprise deployment.

## Future improvements
- Cloud object storage
- PySpark for larger workloads
- CI pipeline
- Data-quality framework such as Great Expectations
- BI dashboard
