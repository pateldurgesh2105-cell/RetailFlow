-- Daily revenue
SELECT order_day, ROUND(SUM(total_amount), 2) AS revenue
FROM fact_sales
GROUP BY order_day
ORDER BY order_day;

-- Monthly revenue
SELECT DATE_TRUNC('month', order_date) AS month,
       ROUND(SUM(total_amount), 2) AS revenue
FROM fact_sales
GROUP BY 1
ORDER BY 1;

-- Top 10 products
SELECT product_id, category, SUM(quantity) AS units_sold,
       ROUND(SUM(total_amount), 2) AS revenue
FROM fact_sales
GROUP BY product_id, category
ORDER BY revenue DESC
LIMIT 10;

-- Repeat customers
SELECT customer_id, COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(total_amount), 2) AS lifetime_value
FROM fact_sales
GROUP BY customer_id
HAVING COUNT(DISTINCT order_id) > 1
ORDER BY lifetime_value DESC;

-- Average order value
SELECT ROUND(AVG(total_amount), 2) AS average_order_value
FROM fact_sales;

-- Return rate
SELECT ROUND(
    100.0 * COUNT(DISTINCT r.order_id) / NULLIF(COUNT(DISTINCT s.order_id),0), 2
) AS return_rate_percent
FROM fact_sales s
LEFT JOIN fact_return r ON s.order_id = r.order_id;
