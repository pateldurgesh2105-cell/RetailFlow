from pathlib import Path
import random
import pandas as pd

random.seed(42)
OUT = Path(__file__).resolve().parents[1] / "data" / "raw"
OUT.mkdir(parents=True, exist_ok=True)

n_customers, n_products, n_orders = 5000, 1000, 20000

customers = pd.DataFrame({
    "customer_id": [f"C{i:05d}" for i in range(1, n_customers + 1)],
    "customer_name": [f"Customer {i}" for i in range(1, n_customers + 1)],
    "city": [random.choice(["Indore","Bhopal","Pune","Mumbai","Delhi","Bengaluru"]) for _ in range(n_customers)],
    "signup_date": pd.date_range("2024-01-01", periods=n_customers, freq="4h").date.astype(str)
})

products = pd.DataFrame({
    "product_id": [f"P{i:04d}" for i in range(1, n_products + 1)],
    "product_name": [f"Product {i}" for i in range(1, n_products + 1)],
    "category": [random.choice(["Electronics","Home","Fashion","Beauty","Sports"]) for _ in range(n_products)],
    "unit_price": [round(random.uniform(200, 75000), 2) for _ in range(n_products)]
})

orders = []
for i in range(1, n_orders + 1):
    pid = random.randint(1, n_products)
    cid = random.randint(1, n_customers)
    dt = pd.Timestamp("2026-01-01") + pd.Timedelta(minutes=random.randint(0, 330000))
    qty = random.randint(1, 5)
    price = products.iloc[pid-1]["unit_price"]
    orders.append([f"O{i:07d}", f"C{cid:05d}", f"P{pid:04d}", dt, qty, price, round(qty*price,2)])
orders = pd.DataFrame(orders, columns=["order_id","customer_id","product_id","order_date","quantity","unit_price","total_amount"])

payments = pd.DataFrame({
    "order_id": orders["order_id"],
    "payment_method": [random.choice(["UPI","CARD","COD","NETBANKING"]) for _ in range(n_orders)],
    "payment_status": [random.choices(["PAID","PENDING","FAILED"], weights=[88,8,4])[0] for _ in range(n_orders)]
})

returns = orders.sample(frac=0.05, random_state=42)[["order_id"]].copy()
returns["return_reason"] = [random.choice(["Damaged","Wrong item","Changed mind","Size issue"]) for _ in range(len(returns))]

# Add a few deliberate quality issues so the validation layer has something real to catch.
orders.loc[0, "quantity"] = 0
orders.loc[1, "total_amount"] = -10
orders.loc[2, "customer_id"] = None
orders = pd.concat([orders, orders.iloc[[3]]], ignore_index=True)

customers.to_csv(OUT/"customers.csv", index=False)
products.to_csv(OUT/"products.csv", index=False)
orders.to_csv(OUT/"orders.csv", index=False)
payments.to_csv(OUT/"payments.csv", index=False)
returns.to_csv(OUT/"returns.csv", index=False)
print(f"Generated data in {OUT}")
