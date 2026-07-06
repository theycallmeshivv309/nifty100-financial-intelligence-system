SELECT
    symbol,
    year_label,
    sales,
    net_profit,

    ROUND(
        (net_profit / sales) * 100,
        2
    ) AS net_profit_margin_pct

FROM fact_profit_loss

WHERE sales > 0

ORDER BY net_profit_margin_pct DESC

LIMIT 20;