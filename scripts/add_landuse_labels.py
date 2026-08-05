import pandas as pd

pluto = pd.read_csv("nyc_pluto_golden.csv")

landuse_map = {
    1: "One and two family homes",
    2: "Multi-family walk-up",
    3: "Multi-family elevator",
    4: "Mixed residential/commercial",
    5: "Commercial and office",
    6: "Industrial",
    7: "Transportation and utility",
    8: "Public facilities",
    9: "Open space and recreation",
    10: "Parking facilities",
    11: "Vacant land"
}

pluto["landuse_label"] = pluto["landuse"].map(landuse_map)
pluto["landuse_label"] = pluto["landuse_label"].fillna("Unknown")

print(pluto["landuse_label"].value_counts())

pluto.to_csv("nyc_pluto_golden.csv", index=False)
print("\nSaved with landuse_label column added")