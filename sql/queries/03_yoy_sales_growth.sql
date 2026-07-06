SELECT
    symbol,
    year_label,
    sales,

    LAG(sales) OVER (
        PARTITION BY symbol
        ORDER BY year_label
    ) AS previous_year_sales,

    ROUND(
        (
            (
                sales -
                LAG(sales) OVER (
                    PARTITION BY symbol
                    ORDER BY year_label
                )
            )
            /
            LAG(sales) OVER (
                PARTITION BY symbol
                ORDER BY year_label
            )
        ) * 100,
        2
    ) AS yoy_growth_pct

FROM fact_profit_loss

WHERE sales > 0

ORDER BY symbol, year_label;