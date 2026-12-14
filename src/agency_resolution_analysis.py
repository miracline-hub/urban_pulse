import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned/service_requests_cleaned_v2.csv")

# Convert resolution time to numeric
df["resolution_hours"] = pd.to_numeric(
    df["resolution_hours"], errors="coerce"
)

# Keep valid resolution records
valid_df = df[
    df["resolution_hours"].notna() &
    (df["resolution_hours"] >= 0)
]

# Calculate median resolution time by agency
result = valid_df.groupby("agency").agg(
    total_requests=("unique_key", "count"),
    median_resolution_hours=("resolution_hours", "median")
).reset_index()

# Sort by median resolution time
result = result.sort_values(
    "median_resolution_hours", ascending=False
)

# Save report
result.to_csv(
    "reports/agency_median_resolution.csv", index=False
)

print("Agency resolution analysis completed!")
print("Report saved: reports/agency_median_resolution.csv")
print(result.head(10))