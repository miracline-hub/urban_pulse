
import requests
import pandas as pd
import os
import time

API_URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

all_records = []
limit = 5000
target_records = 100000

session = requests.Session()

for offset in range(0, target_records, limit):

    params = {
        "$limit": limit,
        "$offset": offset,
        "$order": "created_date ASC, unique_key ASC"
    }

    for attempt in range(3):
        try:
            response = session.get(
                API_URL,
                params=params,
                timeout=180
            )
            response.raise_for_status()
            records = response.json()
            break

        except requests.RequestException as error:
            print("Connection error:", error)
            if attempt == 2:
                raise
            print("Retrying...")
            time.sleep(5)

    if not records:
        break

    all_records.extend(records)

    print("Records downloaded:", len(all_records))
    time.sleep(1)

df = pd.DataFrame(all_records)

os.makedirs("data/raw", exist_ok=True)

file_path = "data/raw/service_requests_raw.csv"
df.to_csv(file_path, index=False)

print("Extraction completed!")
print("Total records:", len(df))
print("Saved file:", file_path)
