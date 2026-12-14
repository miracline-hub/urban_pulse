import pandas as pd
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

print("Reading cleaned dataset...")

df = pd.read_csv(FILE_PATH, low_memory=False)

# Select valid resolution hours
resolution = df.loc[
    df["resolution_hours"].notna()
    & (df["resolution_hours"] >= 0),
    "resolution_hours"
]

print("\nURBAN PULSE - DESCRIPTIVE STATISTICS")
print("------------------------------------")

print("Total records:", len(df))
print("Valid resolution records:", len(resolution))

print("\nMean:", round(resolution.mean(), 2))
print("Median:", round(resolution.median(), 2))
print("Mode:", resolution.mode().head(5).tolist())

print("Minimum:", round(resolution.min(), 2))
print("Maximum:", round(resolution.max(), 2))
print("Range:", round(resolution.max() - resolution.min(), 2))

print("Q1:", round(resolution.quantile(0.25), 2))
print("Q2:", round(resolution.quantile(0.50), 2))
print("Q3:", round(resolution.quantile(0.75), 2))

print("Variance:", round(resolution.var(), 2))
print("Standard Deviation:", round(resolution.std(), 2))

# Save statistics report
os.makedirs("reports", exist_ok=True)

with open("reports/descriptive_statistics.txt", "w") as file:
    file.write("URBAN PULSE - DESCRIPTIVE STATISTICS\n")
    file.write("------------------------------------\n")
    file.write(f"Total records: {len(df)}\n")
    file.write(f"Valid resolution records: {len(resolution)}\n")
    file.write(f"Mean: {resolution.mean():.2f}\n")
    file.write(f"Median: {resolution.median():.2f}\n")
    file.write(f"Mode: {resolution.mode().head(5).tolist()}\n")
    file.write(f"Minimum: {resolution.min():.2f}\n")
    file.write(f"Maximum: {resolution.max():.2f}\n")
    file.write(f"Range: {resolution.max() - resolution.min():.2f}\n")
    file.write(f"Q1: {resolution.quantile(0.25):.2f}\n")
    file.write(f"Q2: {resolution.quantile(0.50):.2f}\n")
    file.write(f"Q3: {resolution.quantile(0.75):.2f}\n")
    file.write(f"Variance: {resolution.var():.2f}\n")
    file.write(f"Standard Deviation: {resolution.std():.2f}\n")

print("\nStatistics report saved successfully!")
print("File: reports/descriptive_statistics.txt")
