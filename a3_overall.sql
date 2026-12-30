-- What is the overall SLA compliance?
SELECT ROUND(AVG(delivery_minutes <= 10) * 100, 2) AS on_time
FROM orders_clean
WHERE status = 'delivered';
