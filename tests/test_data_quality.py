import pandas as pd
import pytest
import json


@pytest.fixture
def df():
    return pd.read_csv("data/processed/clean_jobs.csv")


def test_dataset_not_empty(df):
    assert len(df) > 0


def test_required_columns(df):
    required = [
        "job_id",
        "job_title",
        "location",
        "job_url",
        "updated_at",
        "company"
    ]
    assert list(df.columns) == required


def test_missing_values(df):
    assert df.isnull().sum().sum() == 0


def test_duplicate_records(df):
    assert df.duplicated(
        subset=["company", "job_id"]
    ).sum() == 0


def test_valid_urls(df):
    assert df["job_url"].str.startswith("https://").all()


def test_job_titles(df):
    assert df["job_title"].str.strip().ne("").all()


def test_valid_dates(df):
    dates = pd.to_datetime(
        df["updated_at"], errors="coerce", utc=True
    )
    assert dates.notna().all()


def test_companies(df):
    with open("config/companies.json", encoding="utf-8-sig") as file:
        companies = json.load(file)

    assert set(df["company"]) == set(companies.keys())


def test_valid_job_ids(df):
    assert (df["job_id"] > 0).all()


def test_location_values(df):
    assert df["location"].str.strip().ne("").all()


def test_multiple_companies(df):
    assert df["company"].nunique() > 1


def test_clean_titles(df):
    assert (df["job_title"] == df["job_title"].str.strip()).all()
