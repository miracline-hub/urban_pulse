import pandas as pd
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

print("Reading cleaned dataset...")

df = pd.read_csv(FILE_PATH, low_memory=False)

df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")
df = df.dropna(subset=["created_date"])

df["weekday"] = df["created_date"].dt.day_name()

weekday_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

weekday_requests = (
    df.groupby("weekday")["unique_key"]
    .nunique()
    .reindex(weekday_order)
    .reset_index(name="total_requests")
)

print("\nURBAN PULSE - WEEKDAY ANALYSIS")
print("--------------------------------")
print(weekday_requests.to_string(index=False))

os.makedirs("reports", exist_ok=True)

weekday_requests.to_csv(
    "reports/weekday_complaint_analysis.csv",
    index=False
)

print("\nWeekday analysis saved successfully!")