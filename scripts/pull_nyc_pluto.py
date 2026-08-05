import requests
import pandas as pd

url = "https://data.cityofnewyork.us/resource/64uk-42ks.json"

boroughs = ["MN", "BX", "BK", "QN", "SI"]
all_data = []

for b in boroughs:
    params = {
        "$limit": 600,
        "$select": "bbl,address,ownername,bldgclass,landuse,zipcode,borough,numfloors,yearbuilt",
        "$where": f"borough='{b}'"
    }
    response = requests.get(url, params=params)
    print(f"{b}: status {response.status_code}")
    all_data.extend(response.json())

df = pd.DataFrame(all_data)

print(df.head(10))
print(f"\nTotal property records found: {len(df)}")
print("\nBorough breakdown:")
print(df["borough"].value_counts())

df.to_csv("nyc_pluto_raw.csv", index=False)
print("\nSaved to nyc_pluto_raw.csv")