import pandas as pd
from src.transform import build_fact_sales

def test_total_amount_is_calculated():
    orders = pd.DataFrame({
        "order_id":["O1"], "customer_id":["C1"], "product_id":["P1"],
        "order_date":["2026-01-01"], "quantity":[3],
        "unit_price":[100.0], "total_amount":[999]
    })
    products = pd.DataFrame({"product_id":["P1"], "category":["Electronics"]})
    result = build_fact_sales(orders, products)
    assert result.iloc[0]["total_amount"] == 300.0
