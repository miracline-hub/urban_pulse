import pandas as pd
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

print("Reading cleaned dataset...")

df = pd.read_csv(FILE_PATH, low_memory=False)

df["borough"] = df["borough"].astype("string").str.strip().str.upper()

df = df.dropna(subset=["borough"])
df = df[df["borough"] != ""]

borough_counts = (
    df.groupby("borough")["unique_key"]
    .nunique()
    .sort_values(ascending=False)
    .reset_index(name="total_requests")
)

print("\nURBAN PULSE - BOROUGH-WISE ANALYSIS")
print("-----------------------------------")
print(borough_counts.to_string(index=False))

os.makedirs("reports", exist_ok=True)

borough_counts.to_csv(
    "reports/borough_complaint_analysis.csv",
    index=False
)

print("\nBorough analysis saved successfully!")