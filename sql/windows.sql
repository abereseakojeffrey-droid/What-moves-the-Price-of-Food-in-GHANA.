SELECT
    month, region, commodity, avg_price, real_price,
    LAG(real_price) OVER (PARTITION BY region, commodity ORDER BY month) AS prev_month_price,
    ROUND((real_price - LAG(real_price) OVER (PARTITION BY region, commodity ORDER BY month))
          / LAG(real_price) OVER (PARTITION BY region, commodity ORDER BY month) * 100, 2) AS mom_change_pct,
    AVG(real_price) OVER (PARTITION BY region, commodity ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS rolling_3m_avg
FROM mart
WHERE commodity = 'Maize'
ORDER BY region, month;
