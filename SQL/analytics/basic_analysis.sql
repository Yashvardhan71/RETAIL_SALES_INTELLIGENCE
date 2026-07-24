-- Total Revenue

SELECT
SUM(total_amount) AS total_revenue
FROM orders;

-- Total Orders

SELECT COUNT(*)
FROM orders;

-- Average Order Value

SELECT ROUND(AVG(total_amount),2)
FROM orders;

-- Total Customers

SELECT COUNT(*)
FROM customers;

-- Total Products

SELECT COUNT(*)
FROM products;

-- Revenue by Store

SELECT
s.store_name,
ROUND(SUM(o.total_amount),2) revenue
FROM orders o
JOIN stores s
ON o.store_id=s.store_id
GROUP BY s.store_name
ORDER BY revenue DESC;

-- Revenue by Category

SELECT
c.category_name,
ROUND(SUM(oi.quantity*oi.unit_price),2) revenue
FROM order_items oi
JOIN products p
ON oi.product_id=p.product_id
JOIN categories c
ON p.category_id=c.category_id
GROUP BY c.category_name
ORDER BY revenue DESC;

-- Top 10 Customers

SELECT
c.customer_name,
ROUND(SUM(o.total_amount),2) spending
FROM customers c
JOIN orders o
ON c.customer_id=o.customer_id
GROUP BY c.customer_name
ORDER BY spending DESC
LIMIT 10;

-- Payment Method Distribution

SELECT
payment_method,
COUNT(*)
FROM payments
GROUP BY payment_method
ORDER BY COUNT(*) DESC;

-- Monthly Sales

SELECT
DATE_TRUNC('month',order_date) month,
ROUND(SUM(total_amount),2) revenue
FROM orders
GROUP BY month
ORDER BY month;