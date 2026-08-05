import pandas as pd

pluto = pd.read_csv("nyc_pluto_golden.csv")

borough_names = {
    "MN": "Manhattan",
    "BX": "Bronx",
    "BK": "Brooklyn",
    "QN": "Queens",
    "SI": "Staten Island"
}

pluto["borough_name"] = pluto["borough"].map(borough_names).fillna(pluto["borough"])

summary = pluto.groupby("borough_name").agg(
    property_count=("bbl", "count"),
    unique_owners=("ownername_golden", "nunique"),
    avg_year_built=("yearbuilt", "mean"),
    avg_floors=("numfloors", "mean")
).reset_index()

summary["avg_year_built"] = summary["avg_year_built"].round(0)
summary["avg_floors"] = summary["avg_floors"].round(1)

print(summary.to_string(index=False))

summary.to_csv("borough_analysis.csv", index=False)
print("\nSaved to borough_analysis.csv")