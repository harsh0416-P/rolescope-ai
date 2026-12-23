import requests
import json
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)


def load_companies():
    with open("config/companies.json", encoding="utf-8-sig") as file:
        return json.load(file)


def fetch_jobs(token):
    url = f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs"

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    jobs = response.json()["jobs"]

    if not isinstance(jobs, list):
        raise ValueError("Invalid jobs response")

    return jobs


def save_jobs(jobs, filename):
    path = RAW_DIR / filename

    with open(path, "w", encoding="utf-8") as file:
        json.dump(jobs, file, indent=4, ensure_ascii=False)


def main():
    companies = load_companies()
    all_jobs = []
    failed = []

    for company, token in companies.items():
        try:
            jobs = fetch_jobs(token)

            save_jobs(jobs, f"{token}.json")

            for job in jobs:
                all_jobs.append({**job, "company": company})

            logging.info(f"{company}: {len(jobs)} jobs collected")

        except (requests.RequestException, ValueError, KeyError) as error:
            logging.error(f"{company}: {error}")
            failed.append(company)

    if failed:
        raise RuntimeError(f"Collection incomplete: {failed}")

    save_jobs(all_jobs, "all_jobs.json")

    logging.info(f"Total companies: {len(companies)}")
    logging.info(f"Total jobs: {len(all_jobs)}")
    logging.info("Data collection completed successfully")


if __name__ == "__main__":
    main()
