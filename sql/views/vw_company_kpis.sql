CREATE OR REPLACE VIEW vw_company_kpis AS

SELECT
    symbol,
    year_label,
    sales,
    expenses,
    operating_profit,
    net_profit,
    eps,

    ROUND(
        (net_profit / sales) * 100,
        2
    ) AS net_profit_margin_pct,

    ROUND(
        (operating_profit / sales) * 100,
        2
    ) AS operating_margin_pct

FROM fact_profit_loss

WHERE sales > 0;