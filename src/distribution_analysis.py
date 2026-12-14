import pandas as pd
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

print("Reading cleaned dataset...")

df = pd.read_csv(FILE_PATH, low_memory=False)

data = df.loc[
    df["resolution_hours"].notna()
    & (df["resolution_hours"] >= 0),
    "resolution_hours"
]

skewness = data.skew()

if skewness > 0:
    interpretation = "Positively Skewed (Right-Skewed)"
elif skewness < 0:
    interpretation = "Negatively Skewed (Left-Skewed)"
else:
    interpretation = "Approximately Symmetrical"

print("\nURBAN PULSE - DISTRIBUTION ANALYSIS")
print("-----------------------------------")
print("Valid records:", len(data))
print("Skewness:", round(skewness, 4))
print("Distribution:", interpretation)

os.makedirs("reports", exist_ok=True)

with open("reports/distribution_analysis.txt", "w") as file:
    file.write("URBAN PULSE - DISTRIBUTION ANALYSIS\n")
    file.write("-----------------------------------\n")
    file.write(f"Valid records: {len(data)}\n")
    file.write(f"Skewness: {skewness:.4f}\n")
    file.write(f"Distribution: {interpretation}\n")

print("\nDistribution report saved successfully!")