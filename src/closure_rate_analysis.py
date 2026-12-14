import pandas as pd

df = pd.read_csv("data/cleaned/service_requests_cleaned_v2.csv")

# Identify closed requests using source status
df["status"] = df["status"].astype(str).str.strip().str.upper()
df["is_closed_status"] = df["status"] == "CLOSED"

# Calculate closure rate by borough
result = df.groupby("borough").agg(
    total_requests=("unique_key", "count"),
    closed_requests=("is_closed_status", "sum")
).reset_index()

result["closure_rate_percent"] = (
    result["closed_requests"] / result["total_requests"] * 100
).round(2)

result = result.sort_values(
    "closure_rate_percent", ascending=False
)

result.to_csv("reports/borough_closure_rate.csv", index=False)

print("Closure rate analysis completed!")
print(result)