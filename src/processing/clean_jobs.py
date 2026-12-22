import pandas as pd
import json

with open("data/raw/stripe.json", "r", encoding="utf-8") as file:
    jobs = json.load(file)

df = pd.json_normalize(jobs)

print("Original Shape:", df.shape)
print("Columns:", df.columns.tolist())

df = df[[
    "id",
    "title",
    "location.name",
    "absolute_url",
    "updated_at"
]].copy()

df.columns = [
    "job_id",
    "job_title",
    "location",
    "job_url",
    "updated_at"
]

df["company"] = "Stripe"

df["job_title"] = df["job_title"].str.strip()
df["location"] = df["location"].str.strip()

df = df.replace("", pd.NA)

df = df.dropna(subset=["job_id", "job_title", "job_url"])

df["location"] = df["location"].replace(["N/A", "NULL", "null", "None"], pd.NA).fillna("Unknown")

df["updated_at"] = pd.to_datetime(
    df["updated_at"], errors="coerce", utc=True
)

df = df.sort_values("updated_at", ascending=False)

df = df.drop_duplicates(subset=["job_id"])

df = df.reset_index(drop=True)

print("\nCleaned Dataset:")
print(df.head())

print("\nFinal Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate IDs:")
print(df["job_id"].duplicated().sum())

df.to_csv("data/processed/clean_jobs.csv", index=False)

print("\nCleaned dataset saved successfully")

