from pathlib import Path
import pandas as pd

raw_path = Path("data/raw")

csv_files = list(raw_path.glob("*.csv"))

datasets = {}

for file in csv_files:
    df = pd.read_csv(file)

    datasets[file.stem] = df

    print("=" * 60)
    print(f"Dataset: {file.stem}")
    print("=" * 60)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nHead:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\n")
fund_master = datasets["01_fund_master"]
nav_history = datasets["02_nav_history"]
master_codes=set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])
missing_codes = master_codes - nav_codes
if missing_codes:
    print(missing_codes)
master_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

missing_codes = master_codes - nav_codes

print(f"Fund master codes: {len(master_codes)}")
print(f"NAV history codes: {len(nav_codes)}")
print(f"Missing codes: {len(missing_codes)}")

if missing_codes:
    print("Missing AMFI codes:", missing_codes)
else:
    print("All AMFI codes in fund_master are present in nav_history.")