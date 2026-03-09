SELECT
    product_id,
    SUM(total_amount) as revenue
FROM orders
GROUP BY product_id
ORDER BY revenue DESC