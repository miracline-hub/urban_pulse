import pandas as pd
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

print("Reading cleaned dataset...")

df = pd.read_csv(FILE_PATH, low_memory=False)

df["agency"] = df["agency"].astype("string").str.strip()

df = df.dropna(subset=["agency"])
df = df[df["agency"] != ""]

agency_counts = (
    df.groupby("agency")["unique_key"]
    .nunique()
    .sort_values(ascending=False)
    .reset_index(name="total_requests")
)

print("\nURBAN PULSE - AGENCY WORKLOAD ANALYSIS")
print("--------------------------------------")
print(agency_counts.to_string(index=False))

os.makedirs("reports", exist_ok=True)

agency_counts.to_csv(
    "reports/agency_workload_analysis.csv",
    index=False
)

print("\nAgency analysis saved successfully!")