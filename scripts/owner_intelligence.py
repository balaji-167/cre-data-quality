import pandas as pd

pluto = pd.read_csv("nyc_pluto_golden.csv")

before = pluto.groupby("ownername_clean").size().reset_index(name="property_count_before")
before = before.sort_values("property_count_before", ascending=False)

after = pluto.groupby("ownername_golden").size().reset_index(name="property_count_after")
after = after.sort_values("property_count_after", ascending=False)

print("=== Top owners BEFORE golden record ===")
print(before.head(10).to_string(index=False))

print("\n=== Top owners AFTER golden record ===")
print(after.head(10).to_string(index=False))

decisions = pd.read_csv("final_match_decisions.csv")
confirmed = decisions[decisions["human_decision"] == "yes"]

print("\n=== Proof cases: owners revealed by merging ===")
for _, row in confirmed.iterrows():
    n1_count = (pluto["ownername_clean"] == row["name_1"]).sum()
    n2_count = (pluto["ownername_clean"] == row["name_2"]).sum()
    combined_name = pluto.loc[pluto["ownername_clean"] == row["name_1"], "ownername_golden"]
    if len(combined_name) == 0:
        combined_name = pluto.loc[pluto["ownername_clean"] == row["name_2"], "ownername_golden"]
    if len(combined_name) == 0:
        continue
    golden_name = combined_name.iloc[0]
    total_after = (pluto["ownername_golden"] == golden_name).sum()
    if total_after > 1 and (n1_count >= 1 and n2_count >= 1):
        print(f"'{row['name_1']}' ({n1_count} property) + '{row['name_2']}' ({n2_count} property) "
              f"-> merged into '{golden_name}' now owning {total_after} properties")

multi_property_after = after[after["property_count_after"] > 1]
print(f"\nOwners with more than 1 property, after cleaning: {len(multi_property_after)}")

boroughs_per_owner = pluto.groupby("ownername_golden")["borough"].nunique().reset_index(name="borough_count")
multi_borough = boroughs_per_owner[boroughs_per_owner["borough_count"] > 1]
print(f"Owners with properties in more than 1 borough: {len(multi_borough)}")

after.to_csv("owner_intelligence.csv", index=False)
print("\nSaved to owner_intelligence.csv")