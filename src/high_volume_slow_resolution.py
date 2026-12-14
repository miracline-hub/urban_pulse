import pandas as pd

df = pd.read_csv("data/cleaned/service_requests_cleaned_v2.csv")

df["resolution_hours"] = pd.to_numeric(
    df["resolution_hours"], errors="coerce"
)

valid_df = df[
    df["resolution_hours"].notna() &
    (df["resolution_hours"] >= 0)
]

# Analyse each complaint category
result = valid_df.groupby("complaint_type").agg(
    total_requests=("unique_key", "count"),
    median_resolution_hours=("resolution_hours", "median")
).reset_index()

# Define high volume and long resolution thresholds
volume_threshold = result["total_requests"].quantile(0.75)
resolution_threshold = result["median_resolution_hours"].median()

# Identify high-volume, slow-resolution categories
result["high_volume"] = result["total_requests"] >= volume_threshold
result["long_resolution"] = (
    result["median_resolution_hours"] > resolution_threshold
)

result["priority_category"] = (
    result["high_volume"] & result["long_resolution"]
)

result = result.sort_values(
    ["priority_category", "total_requests"],
    ascending=[False, False]
)

result.to_csv(
    "reports/high_volume_slow_resolution.csv", index=False
)

print("High-volume and slow-resolution analysis completed!")
print(result[result["priority_category"]])
print("Report saved: reports/high_volume_slow_resolution.csv")