import requests
import json

url = "https://boards-api.greenhouse.io/v1/boards/stripe/jobs"

response = requests.get(url, timeout=30)

print("Status Code:", response.status_code)

response.raise_for_status()

data = response.json()
jobs = data["jobs"]

print("Total Jobs:", len(jobs))

for job in jobs[:5]:
    print("Title:", job["title"])
    print("Location:", job["location"]["name"])
    print("Link:", job["absolute_url"])
    print("--------------------")

with open("data/raw/stripe.json", "w", encoding="utf-8") as file:
    json.dump(jobs, file, indent=4, ensure_ascii=False)

print("Data saved successfully")