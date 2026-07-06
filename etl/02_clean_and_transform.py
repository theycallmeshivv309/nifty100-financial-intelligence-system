import pandas as pd
import re

# Load profit and loss data
pnl = pd.read_csv("data/clean/profitandloss.csv")

print("\n🚀 Starting year standardization...\n")

# =====================================================
# YEAR STANDARDIZATION FUNCTION
# =====================================================

def standardize_year(year_value):

    year_str = str(year_value).strip()

    # Handle TTM
    if year_str.upper() == "TTM":
        return {
            "clean_year": "TTM",
            "fiscal_year": None,
            "is_ttm": True,
            "sort_order": 9999
        }

    # Extract 4-digit year
    match = re.search(r"(20\d{2}|19\d{2})", year_str)

    if match:
        fiscal_year = int(match.group(1))

        return {
            "clean_year": year_str,
            "fiscal_year": fiscal_year,
            "is_ttm": False,
            "sort_order": fiscal_year
        }

    # Unknown format
    return {
        "clean_year": year_str,
        "fiscal_year": None,
        "is_ttm": False,
        "sort_order": None
    }

# =====================================================
# APPLY TRANSFORMATION
# =====================================================

transformed = pnl["year"].apply(standardize_year)

# Convert dictionary results into columns
transformed_df = pd.DataFrame(transformed.tolist())

# Merge back into original dataframe
pnl = pd.concat([pnl, transformed_df], axis=1)

# =====================================================
# DISPLAY RESULTS
# =====================================================

print("✅ Year standardization complete!\n")

print(pnl[
    [
        "year",
        "clean_year",
        "fiscal_year",
        "is_ttm",
        "sort_order"
    ]
].head(20))

# Save transformed file
pnl.to_csv("data/processed/profitandloss_transformed.csv", index=False)

print("\n📁 Saved transformed dataset:")
print("data/processed/profitandloss_transformed.csv")


# =====================================================
# COMPUTED FINANCIAL METRICS
# =====================================================

print("\n🚀 Calculating financial metrics...\n")

# Convert numeric columns safely
numeric_cols = [
    "sales",
    "expenses",
    "operating_profit",
    "interest",
    "net_profit"
]

for col in numeric_cols:
    pnl[col] = pd.to_numeric(pnl[col], errors="coerce")

# Net Profit Margin %
pnl["net_profit_margin_pct"] = (
    pnl["net_profit"] / pnl["sales"]
) * 100

# Expense Ratio %
pnl["expense_ratio_pct"] = (
    pnl["expenses"] / pnl["sales"]
) * 100

# Interest Coverage Ratio
pnl["interest_coverage"] = (
    pnl["operating_profit"] / pnl["interest"]
)

# Operating Margin %
pnl["operating_margin_pct"] = (
    pnl["operating_profit"] / pnl["sales"]
) * 100

# Round values
metric_cols = [
    "net_profit_margin_pct",
    "expense_ratio_pct",
    "interest_coverage",
    "operating_margin_pct"
]

pnl[metric_cols] = pnl[metric_cols].round(2)

# =====================================================
# SHOW RESULTS
# =====================================================

print("✅ Financial metrics calculated!\n")

print(
    pnl[
        [
            "company_id",
            "year",
            "net_profit_margin_pct",
            "expense_ratio_pct",
            "interest_coverage",
            "operating_margin_pct"
        ]
    ].head(10)
)

# Save final processed dataset
pnl.to_csv(
    "data/processed/profitandloss_final.csv",
    index=False
)

print("\n📁 Final processed dataset saved:")
print("data/processed/profitandloss_final.csv")