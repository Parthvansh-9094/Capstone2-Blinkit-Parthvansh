-- How does SLA compliance change by week?
SELECT STRFTIME('%W', order_ts) AS week, ROUND(AVG(delivery_minutes <= 10) * 100, 2) AS on_time
FROM orders_clean
WHERE status = 'delivered'
GROUP BY week;
