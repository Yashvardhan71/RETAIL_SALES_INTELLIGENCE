-- Top 10 Products by Revenue

SELECT
    p.product_name,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount/100)),2) AS revenue
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY revenue DESC
LIMIT 10;

-- Business Question:
-- Which products are sold the most by quantity?

SELECT
    p.product_name,
    SUM(oi.quantity) AS total_quantity_sold
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_quantity_sold DESC
LIMIT 10;

-- Business Question:
-- Which products generate the lowest revenue?

SELECT
    p.product_name,
    ROUND(SUM(oi.quantity * oi.unit_price * (1 - oi.discount / 100)),2) AS revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY revenue ASC
LIMIT 10;

-- Business Question:
-- Which categories generate the highest revenue?

SELECT
    c.category_name,
    ROUND(
        SUM(oi.quantity * oi.unit_price * (1 - oi.discount / 100)),
        2
    ) AS revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
JOIN categories c
    ON p.category_id = c.category_id
GROUP BY c.category_name
ORDER BY revenue DESC;

-- Business Question:
-- Which products generate the highest profit?

SELECT
    p.product_name,
    ROUND(
        SUM(
            (oi.unit_price - p.unit_cost)
            * oi.quantity
            * (1 - oi.discount / 100)
        ),
        2
    ) AS total_profit
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_profit DESC
LIMIT 10;

-- Business Question:
-- Who are the top 10 customers by total spending?

SELECT
    c.customer_id,
    c.customer_name,
    ROUND(SUM(o.total_amount),2) AS total_spending
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY total_spending DESC
LIMIT 10;

-- Business Question:
-- Which customers place orders most frequently?

SELECT
    c.customer_id,
    c.customer_name,
    COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY total_orders DESC
LIMIT 10;

-- Business Question:
-- What is the average spending per customer?

SELECT
    c.customer_id,
    c.customer_name,
    ROUND(AVG(o.total_amount),2) AS average_order_value
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY average_order_value DESC;

-- Business Question:
-- Which cities contribute the highest revenue?

SELECT
    c.city,
    ROUND(SUM(o.total_amount),2) AS revenue
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.city
ORDER BY revenue DESC;



-- Business Question:
-- Find the highest revenue generating product in each category.

WITH product_revenue AS (

    SELECT
        c.category_name,
        p.product_name,
        ROUND(
            SUM(
                oi.quantity * oi.unit_price * (1 - oi.discount / 100)
            ),
            2
        ) AS revenue,

        RANK() OVER (

            PARTITION BY c.category_name

            ORDER BY
                SUM(
                    oi.quantity * oi.unit_price * (1 - oi.discount / 100)
                ) DESC

        ) AS product_rank

    FROM order_items oi

    JOIN products p
        ON oi.product_id = p.product_id

    JOIN categories c
        ON p.category_id = c.category_id

    GROUP BY
        c.category_name,
        p.product_name

)

SELECT
    category_name,
    product_name,
    revenue

FROM product_revenue

WHERE product_rank = 1

ORDER BY revenue DESC;


WITH customer_spending AS (

SELECT

    c.customer_id,

    c.customer_name,

    ROUND(SUM(o.total_amount),2) spending,

    RANK() OVER(

        ORDER BY SUM(o.total_amount) DESC

    ) customer_rank

FROM customers c

JOIN orders o

ON c.customer_id=o.customer_id

GROUP BY

    c.customer_id,

    c.customer_name

)

SELECT *

FROM customer_spending

WHERE customer_rank<=3;

-- Business Question:
-- Rank customers by total spending without skipping ranks.

SELECT
    c.customer_id,
    c.customer_name,
    ROUND(SUM(o.total_amount),2) AS spending,

    DENSE_RANK() OVER(

        ORDER BY SUM(o.total_amount) DESC

    ) AS spending_rank

FROM customers c

JOIN orders o
ON c.customer_id = o.customer_id

GROUP BY
    c.customer_id,
    c.customer_name

ORDER BY spending_rank;

-- Business Question:
-- Assign a unique row number to each order.

SELECT

    order_id,

    customer_id,

    total_amount,

    ROW_NUMBER() OVER(

        ORDER BY total_amount DESC

    ) AS row_num

FROM orders;

-- Business Question:
-- Compare current month revenue with previous month.

WITH monthly_sales AS (

SELECT

DATE_TRUNC('month',order_date) month,

ROUND(SUM(total_amount),2) revenue

FROM orders

GROUP BY month

)

SELECT

month,

revenue,

LAG(revenue) OVER(

ORDER BY month

) previous_month_revenue

FROM monthly_sales;

-- Business Question:
-- Display next month's revenue.

WITH monthly_sales AS (

SELECT

DATE_TRUNC('month',order_date) month,

ROUND(SUM(total_amount),2) revenue

FROM orders

GROUP BY month

)

SELECT

month,

revenue,

LEAD(revenue) OVER(

ORDER BY month

) next_month_revenue

FROM monthly_sales;

-- Business Question:
-- Calculate cumulative monthly revenue.

WITH monthly_sales AS (

SELECT

DATE_TRUNC('month',order_date) month,

ROUND(SUM(total_amount),2) revenue

FROM orders

GROUP BY month

)

SELECT

month,

revenue,

SUM(revenue) OVER(

ORDER BY month

) AS running_total

FROM monthly_sales;