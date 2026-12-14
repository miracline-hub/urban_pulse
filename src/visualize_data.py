import pandas as pd
import matplotlib.pyplot as plt
import os

FILE_PATH = "data/cleaned/service_requests_cleaned_v2.csv"

df = pd.read_csv(FILE_PATH, low_memory=False)

data = df.loc[
    df["resolution_hours"].notna()
    & (df["resolution_hours"] >= 0),
    "resolution_hours"
]

os.makedirs("reports", exist_ok=True)

# Original Histogram
plt.figure(figsize=(10, 6))
plt.hist(data, bins=50, edgecolor="black")
plt.title("Resolution Time Distribution - All Records")
plt.xlabel("Resolution Time (Hours)")
plt.ylabel("Number of Requests")
plt.tight_layout()
plt.savefig("reports/resolution_histogram.png")
plt.close()

# Original Boxplot
plt.figure(figsize=(10, 5))
plt.boxplot(data, orientation="horizontal")
plt.title("Resolution Time Boxplot - All Records")
plt.xlabel("Resolution Time (Hours)")
plt.tight_layout()
plt.savefig("reports/resolution_boxplot.png")
plt.close()

# 99th Percentile Zoomed Graphs
limit = data.quantile(0.99)
zoom_data = data[data <= limit]

plt.figure(figsize=(10, 6))
plt.hist(zoom_data, bins=50, edgecolor="black")
plt.title("Resolution Time Distribution - 99th Percentile")
plt.xlabel("Resolution Time (Hours)")
plt.ylabel("Number of Requests")
plt.tight_layout()
plt.savefig("reports/resolution_histogram_zoomed.png")
plt.close()

plt.figure(figsize=(10, 5))
plt.boxplot(zoom_data, orientation="horizontal")
plt.title("Resolution Time Boxplot - 99th Percentile")
plt.xlabel("Resolution Time (Hours)")
plt.tight_layout()
plt.savefig("reports/resolution_boxplot_zoomed.png")
plt.close()

print("All four visualizations created successfully!")