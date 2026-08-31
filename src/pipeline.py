from pathlib import Path
import logging
import pandas as pd
from src.validate import validate_orders
from src.transform import build_fact_sales
from src.load import engine_from_env, init_schema, load_dataframe

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
PROCESSED.mkdir(parents=True, exist_ok=True)

def run():
    logging.info("Starting RetailFlow pipeline")
    customers = pd.read_csv(RAW/"customers.csv")
    products = pd.read_csv(RAW/"products.csv")
    orders = pd.read_csv(RAW/"orders.csv")
    payments = pd.read_csv(RAW/"payments.csv")
    returns = pd.read_csv(RAW/"returns.csv")

    clean_orders, rejected, _ = validate_orders(orders)
    rejected.to_csv(PROCESSED/"rejected_orders.csv", index=False)

    fact = build_fact_sales(clean_orders, products)
    fact.to_csv(PROCESSED/"fact_sales.csv", index=False)

    # Always produce local artifacts. PostgreSQL loading is enabled when the DB is available.
    try:
        engine = engine_from_env()
        init_schema(engine)
        load_dataframe(customers, "dim_customer", engine)
        load_dataframe(products, "dim_product", engine)
        load_dataframe(fact, "fact_sales", engine)
        load_dataframe(payments, "fact_payment", engine)
        load_dataframe(returns, "fact_return", engine)
        load_dataframe(rejected.assign(reason="validation_failed"), "rejected_records", engine)
        logging.info("Loaded data into PostgreSQL")
    except Exception as exc:
        logging.warning("PostgreSQL load skipped: %s", exc)

    logging.info("Pipeline complete: %d valid orders, %d rejected orders", len(clean_orders), len(rejected))

if __name__ == "__main__":
    run()
