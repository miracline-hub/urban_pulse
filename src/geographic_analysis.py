import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned/service_requests_cleaned_v2.csv")

# Convert coordinates to numeric
df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")

# Analyse complaints by borough
borough_result = df.groupby("borough").agg(
    total_complaints=("unique_key", "count"),
    valid_locations=("latitude", "count")
).reset_index()

borough_result = borough_result.sort_values(
    "total_complaints", ascending=False
)

# Save borough analysis
borough_result.to_csv(
    "reports/geographic_borough_analysis.csv", index=False
)

# Keep records with valid coordinates
geo_df = df.dropna(subset=["latitude", "longitude"])

print("Geographic analysis completed!")
print("Records with valid coordinates:", len(geo_df))
print("\nComplaints by borough:")
print(borough_result)