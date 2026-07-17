SELECT
    DATE_TRUNC('month', time) AS month,
    SUM(precipitation_sum) AS total_rainfall,
    AVG(temperature_2m_max) AS avg_max_temp
FROM weather_daily
GROUP BY month
ORDER BY month;
