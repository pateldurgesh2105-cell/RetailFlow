import pandas as pd
from src.validate import validate_orders

def test_duplicate_is_rejected():
    df = pd.DataFrame({
        "order_id": ["O1", "O1"],
        "customer_id": ["C1", "C1"],
        "product_id": ["P1", "P1"],
        "order_date": ["2026-01-01", "2026-01-01"],
        "quantity": [1, 1],
        "unit_price": [100, 100],
        "total_amount": [100, 100],
    })
    clean, rejected, _ = validate_orders(df)
    assert len(clean) == 1
    assert len(rejected) == 1

def test_invalid_amount_is_rejected():
    df = pd.DataFrame({
        "order_id": ["O1"],
        "customer_id": ["C1"],
        "product_id": ["P1"],
        "order_date": ["2026-01-01"],
        "quantity": [1],
        "unit_price": [100],
        "total_amount": [-5],
    })
    clean, rejected, _ = validate_orders(df)
    assert len(clean) == 0
    assert len(rejected) == 1
