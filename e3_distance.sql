-- Is distance a bottleneck, with and without the weakest cluster?
SELECT CASE WHEN distance_km < 1.0 THEN '1. under 1.0 km'
            WHEN distance_km <= 1.5 THEN '2. 1.0 to 1.5 km'
            ELSE '3. over 1.5 km' END AS distance,
       COUNT(*) AS orders,
       ROUND(AVG(delivery_minutes <= 10) * 100, 2) AS all_areas,
       SUM(cluster <> 'Whitefield') AS orders_without_whitefield,
       ROUND(AVG(CASE WHEN cluster <> 'Whitefield'
                 THEN delivery_minutes <= 10 END) * 100, 2) AS without_whitefield
FROM orders_clean
WHERE status = 'delivered'
GROUP BY distance
ORDER BY distance;
