import pandas as pd
import requests
from pathlib import Path
scheme_code = 125497
url = f"https://api.mfapi.in/mf/{scheme_code}"
response=requests.get(url)
data=response.json()
scheme_info = {
    "scheme_code": data["meta"]["scheme_code"],
    "scheme_name": data["meta"]["scheme_name"],
    "fund_house": data["meta"]["fund_house"],
    "latest_nav": data["data"][0]["nav"],
    "nav_date": data["data"][0]["date"]
}
df=pd.DataFrame([scheme_info])
output_path = Path("data/raw/hdfc_top_100_live_nav.csv")
df.to_csv(output_path,index=False)
print(df)
scheme_codes = [119551, 120503, 118632, 119092, 120841]
records=[]
for code in scheme_codes:
    url=f"https://api.mfapi.in/mf/{code}"
    response=requests.get(url)
    data=response.json()
    records.append({
        "scheme_code": data["meta"]["scheme_code"],
        "scheme_name": data["meta"]["scheme_name"],
        "fund_house": data["meta"]["fund_house"],
        "latest_nav": data["data"][0]["nav"],
        "nav_date": data["data"][0]["date"]
    })
    df=pd.DataFrame(records)
    output_path = Path("data/raw/key_schemes_live_nav.csv")
    df.to_csv(output_path,index=False)
    print(df)