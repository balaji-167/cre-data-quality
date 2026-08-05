import pandas as pd

pluto = pd.read_csv("nyc_pluto_golden.csv")
decisions = pd.read_csv("final_match_decisions.csv")
confirmed = decisions[decisions["human_decision"] == "yes"]

proof = []
for golden_name in pluto["ownername_golden"].unique():
    variants = pluto.loc[pluto["ownername_golden"] == golden_name, "ownername_clean"].unique()
    if len(variants) > 1:
        total = (pluto["ownername_golden"] == golden_name).sum()
        proof.append({
            "owner": golden_name,
            "name_variants_found": len(variants),
            "variants": " | ".join(variants),
            "properties_now_linked": total
        })

proof_df = pd.DataFrame(proof).sort_values("properties_now_linked", ascending=False)
print(proof_df.to_string(index=False))
proof_df.to_csv("merge_proof_table.csv", index=False)
print("\nSaved to merge_proof_table.csv")
