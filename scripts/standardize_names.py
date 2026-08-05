import pandas as pd
import re

pluto = pd.read_csv("nyc_pluto_raw.csv")

def clean_name(name):
    if pd.isna(name):
        return name
    n = name.upper()
    n = re.sub(r"[.,]", "", n)
    n = re.sub(r"\s+", " ", n)
    n = n.strip()
    n = re.sub(r"\bL L C\b", "LLC", n)
    n = re.sub(r"\bLLC$", "LLC", n)
    return n

pluto["ownername_clean"] = pluto["ownername"].apply(clean_name)

before = pluto["ownername"].nunique()
after = pluto["ownername_clean"].nunique()

print(f"Unique owner names before cleaning: {before}")
print(f"Unique owner names after cleaning: {after}")
print(f"Names collapsed by cleaning alone: {before - after}")

print("\nExamples where cleaning changed the name:")
changed = pluto[pluto["ownername"] != pluto["ownername_clean"]][["ownername", "ownername_clean"]].drop_duplicates()
print(changed.head(15).to_string(index=False))

pluto.to_csv("nyc_pluto_clean.csv", index=False)
print("\nSaved to nyc_pluto_clean.csv")