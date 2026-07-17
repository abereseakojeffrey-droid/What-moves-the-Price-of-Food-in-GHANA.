SELECT
    DATE_TRUNC('month', CAST(p.date AS DATE)) AS month,
    p.admin1 AS region,
    p.commodity,
    AVG(CAST(p.price AS DOUBLE)) AS avg_price,
    w.total_rainfall,
    w.avg_max_temp,
    c.cpi_value,
    AVG(CAST(p.price AS DOUBLE)) / (c.cpi_value / 100.0) AS real_price
FROM prices p
JOIN monthly_weather w
    ON DATE_TRUNC('month', CAST(p.date AS DATE)) = w.month
JOIN cpi_clean c
    ON YEAR(CAST(p.date AS DATE)) = c.year
GROUP BY DATE_TRUNC('month', CAST(p.date AS DATE)), region, commodity, w.total_rainfall, w.avg_max_temp, c.cpi_value
ORDER BY month, region, commodity;
