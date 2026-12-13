
import pandas as pd
import re
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "Sample_Superstore.csv"
OUTPUT_PATH = BASE_DIR / "dataset" / "cleaned_superstore.csv"

# Load dataset (utf-8-sig handles the BOM correctly)
df = pd.read_csv(DATA_PATH, encoding="utf-8-sig")

print("\n========== ORIGINAL DATASET ==========")
print("Dataset Shape:", df.shape)
print("\nFirst 5 Records:")
print(df.head())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Records:", df.duplicated().sum())

# Create cleaned copy
cleaned_df = df.copy()

# Clean column names
cleaned_df.columns = [
    re.sub(r"[^a-z0-9]+", "_", col.strip().lower()).strip("_")
    for col in cleaned_df.columns
]

# Remove unnecessary row identifier columns
columns_to_drop = ["csvbase_row_id", "row_id"]
cleaned_df.drop(
    columns=columns_to_drop,
    errors="ignore",
    inplace=True
)

# Inspect duplicate records before removing them
duplicates = cleaned_df[
    cleaned_df.duplicated(keep=False)
]

print("\n========== DUPLICATE RECORD INSPECTION ==========")
print("Number of duplicate rows:", len(duplicates))
print(duplicates.to_string(index=False))

# Remove duplicate records
cleaned_df.drop_duplicates(inplace=True)
# Convert date columns
cleaned_df["order_date"] = pd.to_datetime(
    cleaned_df["order_date"], errors="coerce"
)

cleaned_df["ship_date"] = pd.to_datetime(
    cleaned_df["ship_date"], errors="coerce"
)

# Check final dataset
print("\n========== CLEANING RESULTS ==========")
print("Original Rows:", len(df))
print("Cleaned Rows:", len(cleaned_df))
print("Remaining Duplicates:", cleaned_df.duplicated().sum())

print("\nFinal Columns:")
print(cleaned_df.columns.tolist())

print("\nFinal Data Types:")
print(cleaned_df.dtypes)

print("\nRemaining Missing Values:")
print(cleaned_df.isnull().sum())

# Save cleaned dataset
cleaned_df.to_csv(OUTPUT_PATH, index=False)

print("\nCleaned dataset saved successfully!")
