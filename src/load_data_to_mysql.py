import pandas as pd
import pymysql

# Step 1: Load cleaned CSV
df = pd.read_csv(
    "data/cleaned/service_requests_cleaned_v2.csv",
    low_memory=False
)

# Step 2: Select required columns
columns = [
    "unique_key",
    "created_date",
    "closed_date",
    "agency",
    "complaint_type",
    "borough",
    "status",
    "latitude",
    "longitude",
    "resolution_hours",
    "is_closed",
    "created_year",
    "created_month",
    "created_weekday",
    "created_hour"
]

df = df[columns].copy()

# Step 3: Convert date columns
date_columns = ["created_date", "closed_date"]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# Step 4: Remove missing and duplicate IDs
df = df.dropna(subset=["unique_key"])
df = df.drop_duplicates(subset=["unique_key"])

# Step 5: Prepare records
records = []

for row in df.itertuples(index=False, name=None):
    values = []

    for col, value in zip(columns, row):

        if pd.isna(value):
            values.append(None)

        elif col in date_columns:
            values.append(value.to_pydatetime())

        elif col == "unique_key":
            values.append(int(value))

        elif col in [
            "latitude",
            "longitude",
            "resolution_hours"
        ]:
            values.append(float(value))

        elif col in [
            "created_year",
            "created_month",
            "created_hour",
            "is_closed"
        ]:
            values.append(int(value))

        else:
            values.append(value)

    records.append(tuple(values))

# Step 6: Connect to MySQL
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="urban_pulse_db",
    charset="utf8mb4"
)

try:
    with connection.cursor() as cursor:

        sql = """
        INSERT IGNORE INTO service_requests (
            unique_key,
            created_date,
            closed_date,
            agency,
            complaint_type,
            borough,
            status,
            latitude,
            longitude,
            resolution_hours,
            is_closed,
            created_year,
            created_month,
            created_weekday,
            created_hour
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
        """

        # Step 7: Insert records in batches
        for i in range(0, len(records), 1000):

            batch = records[i:i + 1000]

            cursor.executemany(sql, batch)
            connection.commit()

            print(
                f"Processed {min(i + 1000, len(records))} "
                f"/ {len(records)} records"
            )

    print("\nMySQL data loading completed successfully!")
    print("Total CSV records:", len(records))

finally:
    connection.close()