import os
import pandas as pd
from sqlalchemy import create_engine, text

def engine_from_env():
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    name = os.getenv("DB_NAME", "retailflow")
    user = os.getenv("DB_USER", "retailflow")
    password = os.getenv("DB_PASSWORD", "retailflow")
    return create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{name}")

def load_dataframe(df, table, engine, if_exists="append"):
    df.to_sql(table, engine, if_exists=if_exists, index=False, method="multi")

def init_schema(engine):
    sql = open(os.path.join(os.path.dirname(__file__), "..", "sql", "schema.sql"), encoding="utf-8").read()
    with engine.begin() as conn:
        for statement in sql.split(";"):
            if statement.strip():
                conn.execute(text(statement))
