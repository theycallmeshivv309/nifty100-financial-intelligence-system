SELECT
    symbol,
    year_label,
    sales,

    operating_profit,
    net_profit

FROM fact_profit_loss

WHERE year_label = 'Mar 2024'

ORDER BY sales DESC

LIMIT 20;