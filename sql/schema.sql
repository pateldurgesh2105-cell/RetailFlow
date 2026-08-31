CREATE TABLE IF NOT EXISTS dim_customer (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name TEXT NOT NULL,
    city TEXT,
    signup_date DATE
);

CREATE TABLE IF NOT EXISTS dim_product (
    product_id VARCHAR(20) PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    unit_price NUMERIC(12,2)
);

CREATE TABLE IF NOT EXISTS fact_sales (
    order_id VARCHAR(30) PRIMARY KEY,
    customer_id VARCHAR(20) REFERENCES dim_customer(customer_id),
    product_id VARCHAR(20) REFERENCES dim_product(product_id),
    order_date TIMESTAMP,
    order_day DATE,
    quantity INTEGER,
    unit_price NUMERIC(12,2),
    total_amount NUMERIC(14,2),
    category TEXT
);

CREATE TABLE IF NOT EXISTS fact_payment (
    order_id VARCHAR(30),
    payment_method TEXT,
    payment_status TEXT
);

CREATE TABLE IF NOT EXISTS fact_return (
    order_id VARCHAR(30),
    return_reason TEXT
);

CREATE TABLE IF NOT EXISTS rejected_records (
    order_id VARCHAR(30),
    customer_id VARCHAR(20),
    product_id VARCHAR(20),
    order_date TIMESTAMP,
    quantity INTEGER,
    unit_price NUMERIC(12,2),
    total_amount NUMERIC(14,2),
    reason TEXT
);

CREATE INDEX IF NOT EXISTS idx_sales_order_date ON fact_sales(order_date);
CREATE INDEX IF NOT EXISTS idx_sales_customer ON fact_sales(customer_id);
CREATE INDEX IF NOT EXISTS idx_sales_product ON fact_sales(product_id);
