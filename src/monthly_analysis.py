import pandas as pd
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

print("Reading cleaned dataset...")

df = pd.read_csv(FILE_PATH, low_memory=False)

df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")

df = df.dropna(subset=["created_date"])

df["year_month"] = df["created_date"].dt.to_period("M").astype(str)

monthly_requests = (
    df.groupby("year_month")["unique_key"]
    .nunique()
    .reset_index(name="total_requests")
)

monthly_requests = monthly_requests.sort_values("year_month")

print("\nURBAN PULSE - MONTHLY COMPLAINT ANALYSIS")
print("----------------------------------------")
print(monthly_requests.to_string(index=False))

os.makedirs("reports", exist_ok=True)

monthly_requests.to_csv(
    "reports/monthly_complaint_analysis.csv",
    index=False
)

print("\nMonthly analysis saved successfully!")
print("File: reports/monthly_complaint_analysis.csv")