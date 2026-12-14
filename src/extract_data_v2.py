
import requests
import pandas as pd
import random
import time
import os
from datetime import date

API_URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"
OUTPUT_FILE = "data/raw/service_requests_raw_v2.csv"

TOTAL_TARGET = 100000
MONTHS = pd.period_range("2020-01", "2026-12", freq="M")
BASE_TARGET = TOTAL_TARGET // len(MONTHS)
EXTRA = TOTAL_TARGET % len(MONTHS)

session = requests.Session()

def get_data(params):
    for attempt in range(4):
        try:
            response = session.get(API_URL, params=params, timeout=180)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as error:
            print(f"Retry {attempt + 1}/4:", error)
            time.sleep(3)

    raise RuntimeError("API request failed after 4 attempts.")

all_records = []

print("Starting monthly data extraction...")

for index, month in enumerate(MONTHS):
    start_date = month.start_time.strftime("%Y-%m-%d")
    end_date = (month + 1).start_time.strftime("%Y-%m-%d")

    where_clause = (
        f"created_date >= '{start_date}' "
        f"AND created_date < '{end_date}'"
    )

    count_result = get_data({
        "$select": "count(*) as total",
        "$where": where_clause
    })

    available = int(count_result[0]["total"])

    target = BASE_TARGET + (1 if index < EXTRA else 0)
    take = min(target, available)

    if take == 0:
        print(month, "- No records available")
        continue

    max_offset = max(0, available - take)
    offset = random.randint(0, max_offset)

    month_records = []
    while len(month_records) < take:
        batch_limit = min(1000, take - len(month_records))

        batch = get_data({
            "$where": where_clause,
            "$order": "created_date ASC",
            "$limit": batch_limit,
            "$offset": offset + len(month_records)
        })

        if not batch:
            break

        month_records.extend(batch)

    all_records.extend(month_records)
    print(f"{month}: {len(month_records)} records")

    time.sleep(0.2)

df = pd.DataFrame(all_records)

os.makedirs("data/raw", exist_ok=True)

df.to_csv(OUTPUT_FILE, index=False)

print("\nEXTRACTION COMPLETED!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Saved file:", OUTPUT_FILE)

if not df.empty:
    dates = pd.to_datetime(df["created_date"], errors="coerce")
    print("Start date:", dates.min())
    print("End date:", dates.max())
