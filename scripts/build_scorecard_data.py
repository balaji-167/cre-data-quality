import pandas as pd

pluto_raw = pd.read_csv("nyc_pluto_raw.csv")
pluto_golden = pd.read_csv("nyc_pluto_golden.csv")
edgar = pd.read_csv("edgar_companies_raw.csv")
decisions = pd.read_csv("final_match_decisions.csv")

completeness = pluto_raw.isnull().mean() * 100
completeness_df = completeness.reset_index()
completeness_df.columns = ["field", "missing_pct"]
completeness_df["complete_pct"] = 100 - completeness_df["missing_pct"]

summary = pd.DataFrame([
    {"metric": "Total property records", "value": len(pluto_raw)},
    {"metric": "Unique owners before cleaning", "value": pluto_golden["ownername_clean"].nunique()},
    {"metric": "Unique owners after golden record", "value": pluto_golden["ownername_golden"].nunique()},
    {"metric": "Duplicate owners resolved", "value": pluto_golden["ownername_clean"].nunique() - pluto_golden["ownername_golden"].nunique()},
    {"metric": "Candidate pairs reviewed", "value": len(decisions)},
    {"metric": "Confirmed merges", "value": (decisions["human_decision"] == "yes").sum()},
    {"metric": "Rejected as false positives", "value": (decisions["human_decision"] == "no").sum()},
    {"metric": "EDGAR companies checked", "value": len(edgar)},
    {"metric": "Cross-source matches confirmed", "value": 0},
])

print(summary.to_string(index=False))
print("\nField completeness:")
print(completeness_df.to_string(index=False))

summary.to_csv("scorecard_summary.csv", index=False)
completeness_df.to_csv("scorecard_completeness.csv", index=False)
print("\nSaved scorecard_summary.csv and scorecard_completeness.csv")