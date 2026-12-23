import pandas as pd
import json
from pathlib import Path


def load_data():
    with open("data/raw/all_jobs.json", encoding="utf-8") as file:
        jobs = json.load(file)

    return pd.json_normalize(jobs)


def clean_data(df):

    df = df[[
        "id",
        "title",
        "location.name",
        "absolute_url",
        "updated_at",
        "company"
    ]].copy()

    df.columns = [
        "job_id",
        "job_title",
        "location",
        "job_url",
        "updated_at",
        "company"
    ]

    for col in ["job_title", "location", "company", "job_url"]:
        df[col] = df[col].str.strip()

    df = df.replace("", pd.NA)

    df["location"] = df["location"].replace(
        ["N/A", "NULL", "null", "None", "NA"], pd.NA
    ).fillna("Unknown")

    df = df.dropna(
        subset=["job_id", "job_title", "company", "job_url"]
    )

    df["updated_at"] = pd.to_datetime(
        df["updated_at"],
        errors="coerce",
        utc=True
    )

    df = df.sort_values("updated_at", ascending=False)

    df = df.drop_duplicates(
        subset=["company", "job_id"]
    )

    return df.reset_index(drop=True)


def save_data(df):

    path = Path("data/processed/clean_jobs.csv")
    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(path, index=False)

    print("\nCleaned dataset saved successfully")


def main():

    df = load_data()

    print("Original Shape:", df.shape)

    df = clean_data(df)

    print("\nFinal Shape:", df.shape)

    print("\nJobs Per Company:")
    print(df["company"].value_counts())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Records:")
    print(df.duplicated(subset=["company", "job_id"]).sum())

    print("\nUnknown Locations:")
    print((df["location"] == "Unknown").sum())

    print("\nTop 10 Job Locations:")
    print(df["location"].value_counts().head(10))

    save_data(df)


if __name__ == "__main__":
    main()
