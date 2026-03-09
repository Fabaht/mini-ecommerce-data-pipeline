SELECT
    customer_id,
    SUM(total_amount) as revenue
FROM orders
GROUP BY customer_id
ORDER BY revenue DESC
LIMIT 5