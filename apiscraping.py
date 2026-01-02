

import requests
import pandas as pd
import time

API_KEY = "579b464db66ec23bdd0000015829aa2586a44b3c544f76cac6b1d65e"
RESOURCE_ID = "3b01bcb8-0b14-4abf-b6f2-c1bfd384ba69"

BASE_URL = f"https://api.data.gov.in/resource/{RESOURCE_ID}"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

LIMIT = 100
offset = 0
all_records = []

while True:
    params = {
        "api-key": API_KEY,
        "format": "json",
        "limit": LIMIT,
        "offset": offset
    }

    print(f"Fetching AQI records offset={offset}")

    try:
        response = requests.get(
            BASE_URL,
            headers=HEADERS,
            params=params,
            timeout=60
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("Temporary API issue:", e)
        time.sleep(5)
        continue

    data = response.json()
    records = data.get("records", [])

    if not records:
        print("No more data available.")
        break

    all_records.extend(records)
    offset += LIMIT

    time.sleep(1)  # polite delay

# Convert to DataFrame
df = pd.DataFrame(all_records)

# Save to Excel
df.to_excel("Real_Time_Air_Quality_Data.xlsx", index=False)

print(f"✅ DONE. Total AQI records collected: {len(df)}")

