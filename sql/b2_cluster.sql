-- Which cluster has the worst late rate in each city?
WITH c AS (
  SELECT city, cluster, COUNT(*) AS orders,
         SUM(delivery_minutes > 10) AS late
  FROM orders_clean WHERE status = 'delivered'
  GROUP BY city, cluster
)
SELECT city, cluster, orders, late,
       ROUND(100.0 - 100.0 * late / orders, 2) AS on_time,
       DENSE_RANK() OVER (PARTITION BY city ORDER BY 1.0 * late / orders DESC) AS worst_rank
FROM c ORDER BY city, worst_rank;
