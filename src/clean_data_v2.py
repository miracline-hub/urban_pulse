
import pandas as pd
import os

RAW_FILE = "data/raw/service_requests_raw_v2.csv"
CLEAN_FILE = "data/cleaned/service_requests_cleaned_v2.csv"
LOG_FILE = "reports/cleaning_log_v2.txt"

print("Reading new raw dataset...")

df = pd.read_csv(RAW_FILE, low_memory=False)

original_rows = len(df)
print("Original rows:", original_rows)
print("Original columns:", len(df.columns))

# 1. Remove duplicate request IDs
duplicate_count = df["unique_key"].duplicated().sum()
df = df.drop_duplicates(subset="unique_key", keep="first")

# 2. Clean text without changing non-text values
text_columns = df.select_dtypes(include=["object", "str"]).columns

for column in text_columns:
    df[column] = df[column].map(
        lambda value: value.strip() if isinstance(value, str) else value
    )

# 3. Convert date columns
date_columns = ["created_date", "closed_date", "due_date"]

for column in date_columns:
    if column in df.columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

# 4. Convert coordinates
for column in ["latitude", "longitude"]:
    if column in df.columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

# 5. Flag invalid dates
df["invalid_date_flag"] = (
    df["created_date"].isna()
    | (
        df["closed_date"].notna()
        & (df["closed_date"] < df["created_date"])
    )
)

# 6. Create closure indicator
df["is_closed"] = df["closed_date"].notna()

# 7. Calculate resolution hours
df["resolution_hours"] = (
    df["closed_date"] - df["created_date"]
).dt.total_seconds() / 3600

df.loc[
    df["invalid_date_flag"] | (~df["is_closed"]),
    "resolution_hours"
] = pd.NA

# 8. Create time-based fields
df["created_year"] = df["created_date"].dt.year
df["created_month"] = df["created_date"].dt.month
df["created_weekday"] = df["created_date"].dt.day_name()
df["created_hour"] = df["created_date"].dt.hour

# 9. Save cleaned dataset
os.makedirs("data/cleaned", exist_ok=True)
os.makedirs("reports", exist_ok=True)

df.to_csv(CLEAN_FILE, index=False)

# 10. Save cleaning log
with open(LOG_FILE, "w") as log:
    log.write("URBAN PULSE - DATA CLEANING LOG V2\n")
    log.write("----------------------------------\n")
    log.write(f"Original rows: {original_rows}\n")
    log.write(f"Cleaned rows: {len(df)}\n")
    log.write(f"Duplicate IDs removed: {duplicate_count}\n")
    log.write(
        f"Invalid date records flagged: "
        f"{df['invalid_date_flag'].sum()}\n"
    )
    log.write(f"Columns after cleaning: {len(df.columns)}\n")
    log.write(f"Missing values:\n{df.isnull().sum().to_string()}\n")

print("\nDATA CLEANING V2 COMPLETED!")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Duplicate IDs removed:", duplicate_count)
print("Invalid dates flagged:", df["invalid_date_flag"].sum())
print("Final columns:", len(df.columns))
print("Cleaned file:", CLEAN_FILE)
print("Cleaning log:", LOG_FILE)
