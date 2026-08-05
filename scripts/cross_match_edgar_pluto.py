import pandas as pd
import re
from rapidfuzz import fuzz, process

edgar = pd.read_csv("edgar_companies_raw.csv")
pluto = pd.read_csv("nyc_pluto_golden.csv")

def clean_name(name):
    if pd.isna(name):
        return name
    n = name.upper()
    n = re.sub(r"[.,]", "", n)
    n = re.sub(r"\s+", " ", n)
    return n.strip()

edgar["company_clean"] = edgar["company_name"].apply(clean_name)

edgar_names = edgar["company_clean"].dropna().unique().tolist()
pluto_names = pluto["ownername_golden"].dropna().unique().tolist()

print(f"Comparing {len(edgar_names)} EDGAR companies against {len(pluto_names)} PLUTO owners...\n")

def get_numbers(text):
    return set(re.findall(r"\d+", text))

matches_found = []

for e_name in edgar_names:
    result = process.extract(e_name, pluto_names, scorer=fuzz.token_sort_ratio, limit=1)
    for p_name, score, _ in result:
        if score >= 80 and get_numbers(e_name) == get_numbers(p_name):
            matches_found.append((e_name, p_name, score))

matches_df = pd.DataFrame(matches_found, columns=["edgar_company", "pluto_owner", "similarity_score"])
matches_df = matches_df.sort_values("similarity_score", ascending=False)

print(f"Found {len(matches_df)} candidate cross-matches\n")
print(matches_df.to_string(index=False))

matches_df.to_csv("edgar_pluto_crossmatch.csv", index=False)
print("\nSaved to edgar_pluto_crossmatch.csv")