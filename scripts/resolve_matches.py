import pandas as pd

matches = pd.read_csv("categorized_matches.csv")

manual_decisions = {
    ("125- 127 1ST AVENUE LLC", "125-127 1ST AVENUE LLC"): "yes",
    ("SANICOLA I FAMILY LIMITED PARTNERHSIP", "SANICOLA I FAMILY LIMITED PARTNERSHIP"): "yes",
    ("BETH ISRAEL MEDCL CENTER", "BETH ISRAEL MEDICAL CENTER"): "yes",
    ("SEVENTH STREET PROPERTIES ASSOCIATE", "SEVENTH STREET PROPERTIES ASSOCIATES LL C"): "yes",
    ("TWIN BUILDINGS ASSOC", "TWIN BUILDINGS ASSOCIATS"): "yes",
    ("DAVID IKE ESHAGHIAN", "E IKE DAVID ESHANGHIAN"): "yes",
    ("LEMA LEMA ROLANDO A", "LEMA ROLANDO AGUSTIN LEMA"): "yes",
}

def final_decision(row):
    if row["category"] != "needs_review":
        return "yes"
    key = (row["name_1"], row["name_2"])
    return manual_decisions.get(key, "no")

matches["human_decision"] = matches.apply(final_decision, axis=1)

print(matches["human_decision"].value_counts())
matches.to_csv("final_match_decisions.csv", index=False)
print("\nSaved to final_match_decisions.csv")