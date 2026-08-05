import pandas as pd

edgar = pd.read_csv("edgar_companies_raw.csv")
pluto = pd.read_csv("nyc_pluto_raw.csv")

print("=== EDGAR dataset ===")
print(f"Total rows: {len(edgar)}")
print("\nMissing values per column:")
print(edgar.isnull().sum())

print("\n=== NYC PLUTO dataset ===")
print(f"Total rows: {len(pluto)}")
print("\nMissing values per column:")
print(pluto.isnull().sum())

print("\nSample of owner name formatting (PLUTO):")
print(pluto["ownername"].head(20).to_string())

print(f"\nUnique owner names in PLUTO: {pluto['ownername'].nunique()} out of {len(pluto)} rows")