import pandas as pd
import re
from rapidfuzz import fuzz, process

pluto = pd.read_csv("nyc_pluto_clean.csv")

names = pluto["ownername_clean"].dropna().unique().tolist()

print(f"Checking {len(names)} unique owner names for near-duplicates...\n")

def get_numbers(text):
    return set(re.findall(r"\d+", text))

matches_found = []

for name in names:
    result = process.extract(name, names, scorer=fuzz.token_sort_ratio, limit=3)
    for match_name, score, _ in result:
        if match_name == name or score < 85:
            continue

        nums1 = get_numbers(name)
        nums2 = get_numbers(match_name)
        if nums1 != nums2:
            continue

        pair = tuple(sorted([name, match_name]))
        matches_found.append((pair[0], pair[1], score))

matches_df = pd.DataFrame(matches_found, columns=["name_1", "name_2", "similarity_score"])
matches_df = matches_df.drop_duplicates().sort_values("similarity_score", ascending=False)

print(f"Found {len(matches_df)} likely near-duplicate pairs after cleaning + number check\n")
print(matches_df.to_string(index=False))

matches_df.to_csv("near_duplicate_owners.csv", index=False)
print("\nSaved to near_duplicate_owners.csv")