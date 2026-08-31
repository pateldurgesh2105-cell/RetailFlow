import pandas as pd

REQUIRED = {
    "orders": ["order_id","customer_id","product_id","order_date","quantity","unit_price","total_amount"],
    "customers": ["customer_id","customer_name","city","signup_date"],
    "products": ["product_id","product_name","category","unit_price"],
}

def validate_orders(df: pd.DataFrame):
    errors = []
    for col in REQUIRED["orders"]:
        if col not in df.columns:
            errors.append(f"missing_column:{col}")
    if errors:
        return df.iloc[0:0].copy(), df.copy(), errors

    x = df.copy()
    x["order_date"] = pd.to_datetime(x["order_date"], errors="coerce")
    bad = (
        x["order_id"].isna()
        | x["customer_id"].isna()
        | x["product_id"].isna()
        | x["order_date"].isna()
        | (x["quantity"] <= 0)
        | (x["unit_price"] < 0)
        | (x["total_amount"] < 0)
    )
    duplicate = x.duplicated(subset=["order_id"], keep="first")
    bad = bad | duplicate
    rejected = x[bad].copy()
    clean = x[~bad].copy()
    return clean, rejected, errors
