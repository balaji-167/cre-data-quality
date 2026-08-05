import pandas as pd

matches = pd.read_csv("near_duplicate_owners.csv")

def same_word_set(row):
    words1 = set(row["name_1"].split())
    words2 = set(row["name_2"].split())
    return words1 == words2

def is_subset(row):
    words1 = set(row["name_1"].split())
    words2 = set(row["name_2"].split())
    return words1.issubset(words2) or words2.issubset(words1)

def categorize(row):
    if same_word_set(row):
        return "confident_merge_reordered"
    elif is_subset(row):
        return "confident_merge_subset"
    else:
        return "needs_review"

matches["category"] = matches.apply(categorize, axis=1)

print(matches["category"].value_counts())

confident = matches[matches["category"] != "needs_review"]
review = matches[matches["category"] == "needs_review"]

print(f"\nConfident merges (auto-approved): {len(confident)}")
print(f"Needs manual review: {len(review)}")

print("\n--- Needs manual review ---")
print(review[["name_1", "name_2", "similarity_score"]].to_string(index=False))

matches.to_csv("categorized_matches.csv", index=False)
print("\nSaved to categorized_matches.csv")