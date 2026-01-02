import requests
import pandas as pd
from datetime import datetime

BASE_URL = "https://www.data.gov.in/backend/cmspublic/v1/cdos"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

LIMIT = 9
offset = 0
all_data = []

while True:
    params = {
        "filters[field_ds_govt_type]": "Central",
        "filters_not[field_test_user]": 1,
        "filters_not[domain_id]": 777,
        "offset": offset,
        "limit": LIMIT
    }

    print(f"Fetching records offset={offset}")

    r = requests.get(BASE_URL, headers=HEADERS, params=params, timeout=30)
    r.raise_for_status()  

    payload = r.json()
    rows = payload.get("data", {}).get("rows", [])

    if not rows:
        print("No more records found.")
        break

    for row in rows:
        # Convert nomination date
        nominated_on = None
        if row.get("field_nominated_on"):
            nominated_on = datetime.fromtimestamp(
                row["field_nominated_on"][0]
            ).strftime("%Y-%m-%d")

        all_data.append({
            "Name": row.get("title", [None])[0],
            "Designation": row.get("field_designation", [None])[0],
            "Nomination Date": nominated_on,
            "Ministry/Department": ", ".join(
                row.get("field_ministry_department_name", [])
            ),
            "Email ID": row.get("field_dc_email", [None])[0],
            "Address": row.get("field_dc_address", [None])[0],
            "Document Link": row.get("office_memo_url", [None])[0],
            "Document Size (bytes)": row.get("office_memo_filesize", [None])[0]
        })

    offset += LIMIT

# Save to Excel
df = pd.DataFrame(all_data)
df.to_excel("CDO_Central_All_215.xlsx", index=False)

print(f"✅ DONE. Total records scraped: {len(df)}")
