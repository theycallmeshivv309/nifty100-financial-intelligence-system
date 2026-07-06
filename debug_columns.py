import pandas as pd

# Load companies table
companies = pd.read_csv("data/clean/companies.csv")

print("\n===== COMPANIES COLUMNS =====")
print(companies.columns.tolist())

# Load profit and loss table
pnl = pd.read_csv("data/clean/profitandloss.csv")

print("\n===== PROFIT & LOSS COLUMNS =====")
print(pnl.columns.tolist())