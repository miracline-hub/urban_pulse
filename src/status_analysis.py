import pandas as pd
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

print("Reading cleaned dataset...")

df = pd.read_csv(FILE_PATH, low_memory=False)

df["status"] = df["status"].astype("string").str.strip().str.upper()

df = df.dropna(subset=["status"])
df = df[df["status"] != ""]

status_counts = (
    df.groupby("status")["unique_key"]
    .nunique()
    .sort_values(ascending=False)
    .reset_index(name="total_requests")
)

print("\nURBAN PULSE - STATUS ANALYSIS")
print("--------------------------------")
print(status_counts.to_string(index=False))

os.makedirs("reports", exist_ok=True)

status_counts.to_csv(
    "reports/status_analysis.csv",
    index=False
)

print("\nStatus analysis saved successfully!")