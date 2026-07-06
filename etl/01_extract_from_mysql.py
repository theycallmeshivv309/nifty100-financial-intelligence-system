import pandas as pd
from pathlib import Path

# Raw data folder
RAW_DATA_PATH = Path("data/raw")

# Clean output folder
CLEAN_DATA_PATH = Path("data/clean")

# Create clean folder if missing
CLEAN_DATA_PATH.mkdir(parents=True, exist_ok=True)

# Excel files
files = {
    "companies": "companies.xlsx",
    "analysis": "analysis.xlsx",
    "balancesheet": "balancesheet.xlsx",
    "profitandloss": "profitandloss.xlsx",
    "cashflow": "cashflow.xlsx",
    "prosandcons": "prosandcons.xlsx",
    "documents": "documents.xlsx"
}

print("\n🚀 Starting extraction process...\n")

# Process each file
for table_name, file_name in files.items():

    file_path = RAW_DATA_PATH / file_name

    try:
        # Skip first row (branding/title row)
        df = pd.read_excel(file_path, skiprows=1)

        # Clean column names
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
            .str.replace("%", "pct")
            .str.replace("-", "_")
        )

        # Save cleaned CSV
        output_path = CLEAN_DATA_PATH / f"{table_name}.csv"
        df.to_csv(output_path, index=False)

        print(f"✅ Processed: {file_name}")

        print(f"Rows: {df.shape[0]}")
        print(f"Columns: {df.shape[1]}")

        print("\nCleaned Columns:")
        print(df.columns.tolist())

        print("\nFirst 3 Rows:")
        print(df.head(3))

        print("\nSaved to:")
        print(output_path)

        print("\n" + "="*80 + "\n")

    except Exception as e:
        print(f"❌ Failed processing {file_name}")
        print(e)