import pandas as pd
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

print("Reading cleaned dataset...")

df = pd.read_csv(FILE_PATH, low_memory=False)

df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")
df = df.dropna(subset=["created_date"])

df["hour"] = df["created_date"].dt.hour

hourly_requests = (
    df.groupby("hour")["unique_key"]
    .nunique()
    .reindex(range(24), fill_value=0)
    .reset_index(name="total_requests")
)

print("\nURBAN PULSE - HOURLY COMPLAINT ANALYSIS")
print("---------------------------------------")
print(hourly_requests.to_string(index=False))

os.makedirs("reports", exist_ok=True)

hourly_requests.to_csv(
    "reports/hourly_complaint_analysis.csv",
    index=False
)

print("\nHourly analysis saved successfully!")