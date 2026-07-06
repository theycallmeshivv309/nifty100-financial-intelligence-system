import pandas as pd

# Load profit and loss data
pnl = pd.read_csv("data/clean/profitandloss.csv")

print("\n===== UNIQUE YEAR VALUES =====\n")

years = pnl["year"].unique()

for y in sorted(years):
    print(y)