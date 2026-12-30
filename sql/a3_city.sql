-- What is SLA compliance in each city?
SELECT city, ROUND(AVG(delivery_minutes <= 10) * 100, 2) AS on_time
FROM orders_clean
WHERE status = 'delivered'
GROUP BY city;
