import json
import requests
import time
from datetime import date
import os

url = "https://opendata.vancouver.ca/api/explore/v2.1/catalog/datasets/business-licences/records/"


def handle_fetch(url,params):
    retries = 3
    for attempt in range(retries):
        response = requests.get(url,params = params,timeout = 30)
        status = response.status_code
        if status == 200:
            return response.json()
        elif status in (429,500):
            print(f"status code {status}")
            time.sleep(2)
        else:
            raise RuntimeError(f"failed, status code {status}")


def get_all(url):
    all_data = []
    skip = 0
    limit = 20
    while True:
        params = {"limit":limit, "offset":skip, "apikey" : "79976c80aa48f4eb0b9b480ce75187e9cb6ee27370d1b1a0465dbfb3"}
        data = handle_fetch(url,params=params)
        results = data["results"]
        all_data.extend(data["results"])

        skip += limit
        print(f"Fetched: {len(results)}, Total: {len(all_data)}",
          flush=True)

        if not results:
            break
        
        
    return all_data



def save_json(data):
    file_name = f"raw_{date.today()}.json"

    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    return file_name


if __name__ == "__main__":
    rows = get_all(url)
    print(rows)
    print(f"get total {len(rows)}")
    file = save_json(rows)
    print(f"saved to {file}")

