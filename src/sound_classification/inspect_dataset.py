
import pandas as pd
from pathlib import Path

# Locate the ESC-50 metadata file
metadata_path = Path("data/ESC-50/ESC-50-master/meta/esc50.csv")

# Load the dataset metadata
df = pd.read_csv(metadata_path)

# Display all available categories
print("\nALL 50 SOUND CATEGORIES")
print("-----------------------")

category_counts = df["category"].value_counts().sort_index()

for category, count in category_counts.items():
    print(f"{category}: {count} recordings")

# AWARE target categories
target_categories = [
    "siren",
    "door_wood_knock",
    "glass_breaking",
    "crying_baby",
    "dog",
    "car_horn"
]

print("\nAWARE TARGET CATEGORIES")
print("-----------------------")

for category in target_categories:
    count = category_counts.get(category, 0)
    print(f"{category}: {count} recordings")

# Check whether all target categories exist
print("\nTOTAL TARGET RECORDINGS:")
print(df[df["category"].isin(target_categories)].shape[0])
print("\nSAMPLE RECORDINGS")
print("-----------------")

target_df = df[df["category"].isin(target_categories)]

print(
    target_df[
        ["filename", "category", "fold", "esc10", "src_file"]
    ].head(10).to_string(index=False)
)

print("\nRECORDINGS PER FOLD")
print("-------------------")

print(
    target_df.groupby(["category", "fold"])
    .size()
    .unstack(fill_value=0)
)