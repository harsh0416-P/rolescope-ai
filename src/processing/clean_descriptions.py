import json
import html
import re
import pandas as pd

from bs4 import BeautifulSoup
from pathlib import Path


INPUT_FILE = Path(
    "data/raw/descriptions/all_jobs_descriptions.json"
)

OUTPUT_FILE = Path(
    "data/processed/jobs_with_descriptions.csv"
)


def clean_description(text):

    if not text:
        return ""

    text = html.unescape(text)

    soup = BeautifulSoup(text, "html.parser")

    for tag in soup(["script", "style"]):
        tag.decompose()

    text = soup.get_text(separator=" ", strip=True)

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def main():

    with open(INPUT_FILE, encoding="utf-8") as file:
        jobs = json.load(file)

    records = []

    for job in jobs:

        location = job.get("location") or {}

        description = clean_description(
            job.get("content")
        )

        records.append({
            "job_id": job.get("id"),
            "job_title": job.get("title"),
            "company": job.get("company"),
            "location": location.get("name") or "Unknown",
            "job_url": job.get("absolute_url"),
            "updated_at": job.get("updated_at"),
            "first_published": job.get("first_published"),
            "description": description,
            "word_count": len(description.split()),
            "character_count": len(description)
        })

    df = pd.DataFrame(records)

    df["updated_at"] = pd.to_datetime(
        df["updated_at"], utc=True, errors="coerce"
    )

    df = df.sort_values("updated_at", ascending=False)

    df = df.drop_duplicates(
        subset=["company", "job_id"]
    )

    OUTPUT_FILE.parent.mkdir(
        parents=True, exist_ok=True
    )

    df.to_csv(OUTPUT_FILE, index=False)

    print("\n========== CLEANING SUMMARY ==========")

    print("Dataset Shape:", df.shape)
    print("Total Jobs:", len(df))
    print("Empty Descriptions:", (df["word_count"] == 0).sum())

    print("\nWord Count Statistics:")
    print(df["word_count"].describe().round(2))

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nAverage Word Count by Company:")
    print(
        df.groupby("company")["word_count"]
        .mean()
        .round(2)
    )

    print("\nSample Cleaned Description:")

    if not df.empty:
        print(df.iloc[0]["description"][:500])

    print("\nSaved successfully:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
