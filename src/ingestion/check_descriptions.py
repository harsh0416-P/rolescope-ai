import requests

url = "https://boards-api.greenhouse.io/v1/boards/stripe/jobs"

response = requests.get(
    url,
    params={"content": "true"},
    timeout=60
)

response.raise_for_status()

jobs = response.json()["jobs"]

print("Status Code:", response.status_code)
print("Total Jobs:", len(jobs))

if jobs:
    print("Available Fields:", jobs[0].keys())

    description = jobs[0].get("content") or ""

    print("Job Title:", jobs[0]["title"])
    print("Description Length:", len(description))

    print("\nDescription Preview:")
    print(description[:500])

    count = sum(bool(job.get("content")) for job in jobs)

    print("\nJobs with descriptions:", count)
