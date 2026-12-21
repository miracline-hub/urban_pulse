
import pandas as pd
import pymysql
import certifi
import tomllib
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "data" / "cleaned" / "service_requests_cleaned_v2.csv"
SECRETS_FILE = BASE_DIR / ".streamlit" / "secrets.toml"

# Read TiDB credentials securely
with open(SECRETS_FILE, "rb") as file:
    secrets = tomllib.load(file)

db = secrets["tidb"]

# Read cleaned dataset
df = pd.read_csv(CSV_FILE, low_memory=False)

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
df = df.drop_duplicates(subset=["unique_key"])

# Convert missing values and pandas values for MySQL
df = df.astype(object).where(pd.notna(df), None)

rows = []
for row in df.itertuples(index=False, name=None):
    cleaned_row = []
    for value in row:
        if pd.isna(value):
            cleaned_row.append(None)
        elif hasattr(value, "to_pydatetime"):
            cleaned_row.append(value.to_pydatetime())
        elif hasattr(value, "item"):
            cleaned_row.append(value.item())
        else:
            cleaned_row.append(value)
    rows.append(tuple(cleaned_row))

connection = pymysql.connect(
    host=db["host"],
    port=int(db["port"]),
    user=db["user"],
    password=db["password"],
    database=db["database"],
    charset="utf8mb4",
    ssl={"ca": certifi.where()},
    ssl_verify_cert=True,
    ssl_verify_identity=True,
    connect_timeout=30,
    read_timeout=120,
    write_timeout=120
)

insert_sql = """
INSERT IGNORE INTO service_requests (
    unique_key, created_date, closed_date, agency,
    complaint_type, borough, status, latitude,
    longitude, resolution_hours, is_closed,
    created_year, created_month, created_weekday,
    created_hour
) VALUES (
    %s, %s, %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s, %s
)
"""

try:
    with connection.cursor() as cursor:
        total = len(rows)

        for start in range(0, total, 500):
            batch = rows[start:start + 500]
            cursor.executemany(insert_sql, batch)
            connection.commit()

            print(f"Uploaded {min(start + len(batch), total)} / {total} records")

        cursor.execute("SELECT COUNT(*) FROM service_requests")
        count = cursor.fetchone()[0]

    print("\nUpload completed!")
    print(f"Total records in TiDB: {count}")

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()
