import pandas as pd

def build_fact_sales(orders, products):
    x = orders.merge(products[["product_id","category"]], on="product_id", how="left")
    x["order_date"] = pd.to_datetime(x["order_date"])
    x["order_day"] = x["order_date"].dt.date
    x["total_amount"] = (x["quantity"] * x["unit_price"]).round(2)
    return x[[
        "order_id","customer_id","product_id","order_date","order_day",
        "quantity","unit_price","total_amount","category"
    ]]

def build_dim_date(order_dates):
    dates = pd.to_datetime(pd.Series(order_dates)).dt.normalize().drop_duplicates()
    return pd.DataFrame({
        "date_key": dates.dt.strftime("%Y%m%d").astype(int),
        "calendar_date": dates.dt.date,
        "year": dates.dt.year,
        "month": dates.dt.month,
        "day": dates.dt.day
    })
