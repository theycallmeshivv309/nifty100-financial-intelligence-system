CREATE TABLE IF NOT EXISTS dim_company (
    symbol VARCHAR(20) PRIMARY KEY,
    company_name TEXT,
    sector TEXT,
    company_logo TEXT,
    website TEXT,
    nse_url TEXT,
    bse_url TEXT,
    face_value NUMERIC,
    book_value NUMERIC
);

CREATE TABLE IF NOT EXISTS fact_profit_loss (
    id SERIAL PRIMARY KEY,

    symbol VARCHAR(20),
    year_label VARCHAR(20),

    sales NUMERIC,
    expenses NUMERIC,
    operating_profit NUMERIC,
    opm_pct NUMERIC,
    net_profit NUMERIC,
    eps NUMERIC,

    FOREIGN KEY (symbol)
    REFERENCES dim_company(symbol)
);