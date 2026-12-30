-- How does SLA compliance differ by time of day?
SELECT CASE WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) <= 10 THEN '1. Morning'
            WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) <= 14 THEN '2. Midday'
            WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) <= 18 THEN '3. Afternoon'
            WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) <= 21 THEN '4. Evening'
            ELSE '5. Night' END AS day_part,
       COUNT(*) AS orders,
       SUM(delivery_minutes > 10) AS late,
       ROUND(AVG(delivery_minutes <= 10) * 100, 2) AS on_time
FROM orders_clean
WHERE status = 'delivered'
GROUP BY day_part
ORDER BY day_part;
