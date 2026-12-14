import pandas as pd
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

print("Reading cleaned dataset...")

df = pd.read_csv(FILE_PATH, low_memory=False)

df["complaint_type"] = df["complaint_type"].astype("string").str.strip()

df = df.dropna(subset=["complaint_type"])
df = df[df["complaint_type"] != ""]

category_counts = (
    df.groupby("complaint_type")["unique_key"]
    .nunique()
    .sort_values(ascending=False)
)

top_10 = category_counts.head(10).reset_index()
top_10.columns = ["complaint_type", "total_requests"]

print("\nURBAN PULSE - TOP 10 COMPLAINT CATEGORIES")
print("-----------------------------------------")
print(top_10.to_string(index=False))

os.makedirs("reports", exist_ok=True)

top_10.to_csv(
    "reports/top_10_complaint_categories.csv",
    index=False
)

print("\nCategory analysis saved successfully!")