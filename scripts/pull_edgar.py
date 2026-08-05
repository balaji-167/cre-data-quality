import requests
import pandas as pd

headers = {
    "User-Agent": "Balaji Reddy balaji.k1607@gmail.com"
}

url = "https://www.sec.gov/files/company_tickers.json"

response = requests.get(url, headers=headers)
data = response.json()

df = pd.DataFrame.from_dict(data, orient="index")
df.columns = ["cik", "ticker", "company_name"]

keywords = ["REIT", "REALTY", "PROPERT", "REAL ESTATE", "TRUST", "ESTATES"]
pattern = "|".join(keywords)

re_df = df[df["company_name"].str.upper().str.contains(pattern, na=False)]

print(re_df.head(15))
print(f"\nTotal companies found overall: {len(df)}")
print(f"Real estate related companies found: {len(re_df)}")

re_df.to_csv("edgar_companies_raw.csv", index=False)
print("Saved to edgar_companies_raw.csv")