import pandas as pd

pluto = pd.read_csv("nyc_pluto_clean.csv")
decisions = pd.read_csv("final_match_decisions.csv")

confirmed = decisions[decisions["human_decision"] == "yes"]

name_map = {}

def find_root(name, mapping):
    while name in mapping:
        name = mapping[name]
    return name

for _, row in confirmed.iterrows():
    n1, n2 = row["name_1"], row["name_2"]
    root1 = find_root(n1, name_map)
    root2 = find_root(n2, name_map)
    if root1 != root2:
        winner = min(root1, root2, key=len)
        loser = root2 if winner == root1 else root1
        name_map[loser] = winner

pluto["ownername_golden"] = pluto["ownername_clean"].apply(lambda x: find_root(x, name_map))

before = pluto["ownername_clean"].nunique()
after = pluto["ownername_golden"].nunique()

print(f"Unique owners before golden record: {before}")
print(f"Unique owners after golden record: {after}")
print(f"Owners collapsed through matching: {before - after}")

print("\nExample merges:")
merged_examples = pluto[pluto["ownername_clean"] != pluto["ownername_golden"]][["ownername_clean", "ownername_golden"]].drop_duplicates()
print(merged_examples.to_string(index=False))

pluto.to_csv("nyc_pluto_golden.csv", index=False)
print("\nSaved to nyc_pluto_golden.csv")