import os
import pandas as pd
import pymysql
from dotenv import load_dotenv

# Load database password from .env
load_dotenv()
mysql_password = os.getenv("MYSQL_PASSWORD")

if not mysql_password:
    raise ValueError("MYSQL_PASSWORD not found in .env file")

# Load cleaned dataset
df = pd.read_csv(
    "data/cleaned/service_requests_cleaned_v2.csv",
    low_memory=False
)

columns = [
    "unique_key", "created_date", "closed_date", "agency",
    "complaint_type", "borough", "status", "latitude",
    "longitude", "resolution_hours", "is_closed",
    "created_year", "created_month", "created_weekday",
    "created_hour"
]

missing = [col for col in columns if col not in df.columns]
if missing:
    raise ValueError(f"Missing CSV columns: {missing}")

df = df[columns].copy()

# Clean IDs and dates
df["unique_key"] = pd.to_numeric(df["unique_key"], errors="coerce")
df = df.dropna(subset=["unique_key"])
df = df.drop_duplicates(subset=["unique_key"])
df["unique_key"] = df["unique_key"].astype("int64")

date_columns = ["created_date", "closed_date"]
for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

print("Valid unique records to load:", len(df))

# Connect to local MySQL
connection = pymysql.connect(
    host="localhost",
    user="root",
    password=mysql_password,
    database="urban_pulse_db",
    charset="utf8mb4"
)

sql = """
INSERT INTO service_requests (
    unique_key, created_date, closed_date, agency,
    complaint_type, borough, status, latitude,
    longitude, resolution_hours, is_closed,
    created_year, created_month, created_weekday,
    created_hour
)
VALUES (
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s
)
"""

date_columns = ["created_date", "closed_date"]
float_columns = ["latitude", "longitude", "resolution_hours"]
int_columns = [
    "unique_key", "is_closed", "created_year",
    "created_month", "created_hour"
]

try:
    with connection.cursor() as cursor:
        for start in range(0, len(df), 1000):
            batch_df = df.iloc[start:start + 1000]
            records = []

            for row in batch_df.itertuples(index=False, name=None):
                values = []

                for col, value in zip(columns, row):
                    if pd.isna(value):
                        values.append(None)
                    elif col in date_columns:
                        values.append(value.to_pydatetime())
                    elif col in int_columns:
                        values.append(int(value))
                    elif col in float_columns:
                        values.append(float(value))
                    else:
                        values.append(str(value))

                records.append(tuple(values))

            cursor.executemany(sql, records)
            connection.commit()

            print(
                f"Loaded {min(start + 1000, len(df))} "
                f"/ {len(df)} records"
            )

        cursor.execute("SELECT COUNT(*) FROM service_requests")
        database_count = cursor.fetchone()[0]

    print("\nData loading finished.")
    print("CSV records:", len(df))
    print("MySQL table records:", database_count)

    if database_count == len(df):
        print("SUCCESS: Record count validation passed.")
    else:
        print("WARNING: Record counts do not match.")

finally:
    connection.close()
