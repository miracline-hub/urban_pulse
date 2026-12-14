import pandas as pd
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

print("Reading cleaned dataset...")

df = pd.read_csv(FILE_PATH, low_memory=False)

# Select valid resolution hours
data = df.loc[
    df["resolution_hours"].notna()
    & (df["resolution_hours"] >= 0),
    "resolution_hours"
]

# Calculate IQR
Q1 = data.quantile(0.25)
Q3 = data.quantile(0.75)
IQR = Q3 - Q1

lower_limit = Q1 - (1.5 * IQR)
upper_limit = Q3 + (1.5 * IQR)

# Identify outliers
outliers = data[
    (data < lower_limit) | (data > upper_limit)
]

print("\nURBAN PULSE - OUTLIER ANALYSIS")
print("--------------------------------")
print("Valid records:", len(data))
print("Q1:", round(Q1, 2))
print("Q3:", round(Q3, 2))
print("IQR:", round(IQR, 2))
print("Lower limit:", round(lower_limit, 2))
print("Upper limit:", round(upper_limit, 2))
print("Number of outliers:", len(outliers))
print("Outlier percentage:", round(len(outliers) / len(data) * 100, 2), "%")

# Save report
os.makedirs("reports", exist_ok=True)

with open("reports/outlier_analysis.txt", "w") as file:
    file.write("URBAN PULSE - OUTLIER ANALYSIS\n")
    file.write("--------------------------------\n")
    file.write(f"Valid records: {len(data)}\n")
    file.write(f"Q1: {Q1:.2f}\n")
    file.write(f"Q3: {Q3:.2f}\n")
    file.write(f"IQR: {IQR:.2f}\n")
    file.write(f"Lower limit: {lower_limit:.2f}\n")
    file.write(f"Upper limit: {upper_limit:.2f}\n")
    file.write(f"Number of outliers: {len(outliers)}\n")
    file.write(
        f"Outlier percentage: {len(outliers) / len(data) * 100:.2f}%\n"
    )

print("\nOutlier report saved successfully!")
print("File: reports/outlier_analysis.txt")
