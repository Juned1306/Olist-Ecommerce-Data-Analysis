-- Olist e-commerce analysis: MySQL 8 queries
-- Run these one at a time in MySQL Workbench after load_to_mysql.py finishes.
-- Tables: orders, customers, order_items, payments, reviews, products, sellers, category_translation
-- Revenue = SUM(order_items.price); freight is excluded. Say that in your write-up.
-- "Delivered" = order_status = 'delivered' AND a delivery date exists (same rule as analysis.py).

USE olist;

-- Sanity check: row counts (compare with the CSV sizes)
SELECT 'orders' AS tbl, COUNT(*) AS n FROM orders
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL SELECT 'reviews', COUNT(*) FROM reviews
UNION ALL SELECT 'customers', COUNT(*) FROM customers;

-- Q1. Monthly revenue and order count (delivered orders only)
SELECT DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS month,
       COUNT(DISTINCT o.order_id)                       AS orders,
       ROUND(SUM(oi.price), 2)                          AS revenue
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY month
ORDER BY month;

-- Q2. Top 10 product categories by revenue
SELECT COALESCE(t.product_category_name_english, p.product_category_name, 'unknown') AS category,
       ROUND(SUM(oi.price), 2) AS revenue,
       COUNT(*)                AS items_sold
FROM order_items oi
JOIN orders o   ON o.order_id = oi.order_id AND o.order_status = 'delivered'
                AND o.order_delivered_customer_date IS NOT NULL
JOIN products p ON p.product_id = oi.product_id
LEFT JOIN category_translation t ON t.product_category_name = p.product_category_name
GROUP BY category
ORDER BY revenue DESC
LIMIT 10;

-- Q3. Do late deliveries get lower review scores?
-- Some orders have several reviews, so keep only the latest one per order (window function).
WITH ranked_reviews AS (
    SELECT order_id, review_score,
           ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY review_answer_timestamp DESC) AS rn
    FROM reviews
),
latest_review AS (
    SELECT order_id, review_score AS score
    FROM ranked_reviews
    WHERE rn = 1
)
SELECT CASE WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
            THEN 'late' ELSE 'on_time_or_early' END AS delivery_status,
       COUNT(*)                 AS orders,
       ROUND(AVG(r.score), 2)   AS avg_review_score
FROM orders o
JOIN latest_review r ON r.order_id = o.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY delivery_status;

-- Q4. Repeat customers
-- customer_id is new for every order; customer_unique_id identifies the real person.
WITH per_customer AS (
    SELECT c.customer_unique_id, COUNT(DISTINCT o.order_id) AS n_orders
    FROM orders o
    JOIN customers c ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
      AND o.order_delivered_customer_date IS NOT NULL
    GROUP BY c.customer_unique_id
)
SELECT COUNT(*)                                     AS customers,
       SUM(n_orders > 1)                            AS repeat_customers,
       ROUND(100 * SUM(n_orders > 1) / COUNT(*), 2) AS repeat_pct
FROM per_customer;

-- Q5. Top 3 sellers by revenue in every seller state (window function)
WITH seller_rev AS (
    SELECT s.seller_state, s.seller_id, ROUND(SUM(oi.price), 2) AS revenue
    FROM order_items oi
    JOIN orders o  ON o.order_id = oi.order_id AND o.order_status = 'delivered'
                   AND o.order_delivered_customer_date IS NOT NULL
    JOIN sellers s ON s.seller_id = oi.seller_id
    GROUP BY s.seller_state, s.seller_id
),
ranked AS (
    SELECT seller_state, seller_id, revenue,
           RANK() OVER (PARTITION BY seller_state ORDER BY revenue DESC) AS rnk
    FROM seller_rev
)
SELECT seller_state, seller_id, revenue, rnk
FROM ranked
WHERE rnk <= 3
ORDER BY seller_state, rnk;

-- Q6 (bonus). Average delivery time by customer state
SELECT c.customer_state,
       COUNT(*) AS orders,
       ROUND(AVG(DATEDIFF(o.order_delivered_customer_date, o.order_purchase_timestamp)), 1) AS avg_delivery_days
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY c.customer_state
ORDER BY avg_delivery_days DESC;
