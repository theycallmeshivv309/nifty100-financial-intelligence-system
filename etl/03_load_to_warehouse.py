import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
from pathlib import Path

# Load environment variables
load_dotenv()

# Database credentials
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Database connection
DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}@"
    f"{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL)

# Data path
CLEAN_DATA_PATH = Path("data/clean")

print("\n🚀 Starting warehouse load...\n")

# =====================================================
# BUILD dim_company FROM UNIQUE SYMBOLS
# =====================================================

try:
    pnl_df = pd.read_csv(CLEAN_DATA_PATH / "profitandloss.csv")

    # Create unique company symbols
    dim_company_df = pd.DataFrame()

    dim_company_df["symbol"] = pnl_df["company_id"].unique()

    # Add placeholder columns
    dim_company_df["company_name"] = dim_company_df["symbol"]
    dim_company_df["sector"] = None
    dim_company_df["company_logo"] = None
    dim_company_df["website"] = None
    dim_company_df["nse_url"] = None
    dim_company_df["bse_url"] = None
    dim_company_df["face_value"] = None
    dim_company_df["book_value"] = None

    # Load dimension table
    dim_company_df.to_sql(
        "dim_company",
        engine,
        if_exists="append",
        index=False
    )

    print("✅ dim_company loaded successfully!")
    print(f"Rows Loaded: {len(dim_company_df)}")

except Exception as e:
    print("❌ Failed loading dim_company")
    print(e)

# =====================================================
# LOAD fact_profit_loss
# =====================================================

try:
    pnl_df = pnl_df.rename(columns={
        "company_id": "symbol",
        "opm_percentage": "opm_pct",
        "year": "year_label"
    })

    pnl_df = pnl_df[
        [
            "symbol",
            "year_label",
            "sales",
            "expenses",
            "operating_profit",
            "opm_pct",
            "net_profit",
            "eps"
        ]
    ]

    pnl_df.to_sql(
        "fact_profit_loss",
        engine,
        if_exists="append",
        index=False
    )

    print("\n✅ fact_profit_loss loaded successfully!")
    print(f"Rows Loaded: {len(pnl_df)}")

except Exception as e:
    print("\n❌ Failed loading fact_profit_loss")
    print(e)

print("\n🎉 Warehouse load complete!")