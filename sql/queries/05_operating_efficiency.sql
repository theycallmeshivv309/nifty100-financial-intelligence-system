SELECT
    symbol,
    year_label,
    sales,
    operating_profit,

    ROUND(
        (operating_profit / sales) * 100,
        2
    ) AS operating_margin_pct

FROM fact_profit_loss

WHERE sales > 0

ORDER BY operating_margin_pct DESC

LIMIT 20;
