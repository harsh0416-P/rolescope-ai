import requests
import json

with open("config/companies.json", encoding="utf-8-sig") as file:
    companies = json.load(file)

total = 0

for company, token in companies.items():

    url = f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        jobs = response.json()["jobs"]

        print(company, ":", len(jobs), "jobs")

        total += len(jobs)

    except (requests.RequestException, KeyError, ValueError) as error:
        print(company, "Failed:", error)

print("\nTotal Jobs:", total)
