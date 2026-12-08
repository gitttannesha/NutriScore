
import pandas as pd
import os
import glob

data_path = "../data"

print("\n--- CSV FILES IN DATA FOLDER ---")

for file in glob.glob(os.path.join(data_path, "*.csv")):
    df = pd.read_csv(file)

    print(f"\nFile: {os.path.basename(file)}")
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())

    if "user_id" in df.columns:
        print("Unique users:", df["user_id"].nunique())

    if "barcode" in df.columns:
        print("Unique barcodes:", df["barcode"].nunique())

    if "health_score" in df.columns:
        print("Unique health scores:", df["health_score"].nunique())

