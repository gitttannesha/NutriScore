
import pandas as pd

df = pd.read_csv("../data/merged_dataset.csv")

print("\n--- ALL COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- BARCODE DISTRIBUTION ---")
if "barcode" in df.columns:
    print(df["barcode"].value_counts())

print("\n--- PRODUCT NAME COLUMNS ---")
for col in df.columns:
    if "product" in col.lower() or "name" in col.lower():
        print(f"\nColumn: {col}")
        print(df[col].value_counts().head(10))

print("\n--- HEALTH SCORE FREQUENCY ---")
print(df["health_score"].value_counts().head(15))

print("\n--- UNIQUE HEALTH SCORES ---")
print(df["health_score"].nunique())

print("\n--- FEATURE STATISTICS ---")
print(df.describe().T)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- BARCODE-WISE HEALTH SCORES ---")
if "barcode" in df.columns:
    print(
        df.groupby("barcode")["health_score"]
        .agg(["count", "mean", "min", "max", "std"])
    )
