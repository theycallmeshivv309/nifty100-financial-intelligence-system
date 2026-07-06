SELECT
    symbol,
    sales,

    RANK() OVER (
        ORDER BY sales DESC
    ) AS revenue_rank

FROM fact_profit_loss;
