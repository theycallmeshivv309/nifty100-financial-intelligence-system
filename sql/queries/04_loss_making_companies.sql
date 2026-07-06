SELECT
    symbol,
    year_label,
    sales,
    net_profit

FROM fact_profit_loss

WHERE net_profit < 0

ORDER BY net_profit ASC;