import requests
import json
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

OUTPUT_DIR = Path("data/raw/descriptions")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_companies():
    with open("config/companies.json", encoding="utf-8-sig") as file:
        return json.load(file)


def fetch_jobs(token):
    url = f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs"

    response = requests.get(
        url,
        params={"content": "true"},
        timeout=60
    )

    response.raise_for_status()

    return response.json()["jobs"]


def save_jobs(jobs, filename):
    path = OUTPUT_DIR / filename

    with open(path, "w", encoding="utf-8") as file:
        json.dump(jobs, file, indent=2, ensure_ascii=False)


def main():
    companies = load_companies()
    all_jobs = []
    failed = []

    for company, token in companies.items():
        try:
            logging.info(f"Fetching {company}")

            jobs = fetch_jobs(token)

            for job in jobs:
                job["company"] = company

            descriptions = sum(
                bool(job.get("content")) for job in jobs
            )

            save_jobs(jobs, f"{token}.json")

            all_jobs.extend(jobs)

            logging.info(
                f"{company}: {len(jobs)} jobs | "
                f"{descriptions} descriptions"
            )

        except (requests.RequestException, KeyError, ValueError) as error:
            logging.error(f"{company}: {error}")
            failed.append(company)

    if failed:
        raise RuntimeError(f"Failed companies: {failed}")

    save_jobs(all_jobs, "all_jobs_descriptions.json")

    total_descriptions = sum(
        bool(job.get("content")) for job in all_jobs
    )

    print("\n========== COLLECTION SUMMARY ==========")
    print("Companies:", len(companies))
    print("Total Jobs:", len(all_jobs))
    print("Available Descriptions:", total_descriptions)
    print("Missing Descriptions:", len(all_jobs) - total_descriptions)

    if all_jobs:
        coverage = total_descriptions / len(all_jobs) * 100
        print(f"Description Coverage: {coverage:.2f}%")

    print("\nData collection completed successfully!")


if __name__ == "__main__":
    main()
