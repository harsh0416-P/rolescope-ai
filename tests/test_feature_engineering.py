import pandas as pd
import pytest

from src.processing.clean_descriptions import clean_description

from src.processing.extract_experience import extract_experience

from src.processing.feature_engineering import (
    classify_seniority,
    classify_work_mode
)


def test_html_cleaning():
    text = "&lt;p&gt;Python Developer&lt;/p&gt;"
    assert clean_description(text) == "Python Developer"


def test_empty_description():
    assert clean_description(None) == ""


def test_special_skills():
    text = "<p>C++ C# .NET Node.js</p>"
    assert clean_description(text) == "C++ C# .NET Node.js"


def test_script_removal():
    text = "<script>alert(1)</script><p>Python</p>"
    assert clean_description(text) == "Python"


@pytest.mark.parametrize(
    "text, minimum, maximum",
    [
        ("3+ years of experience", 3, None),
        ("2-5 years of experience", 2, 5),
        ("7 years of professional experience", 7, None),
        ("No experience required", None, None),
        ("Founded 10 years ago", None, None)
    ]
)
def test_experience(text, minimum, maximum):
    result = extract_experience(text)
    assert result[0] == minimum
    assert result[1] == maximum


def test_multiple_experience():
    text = "5 years of experience and 2 years of Python experience"
    assert extract_experience(text)[2] == 2


@pytest.mark.parametrize(
    "title, experience, expected",
    [
        ("Data Analyst Intern", 0, "Intern"),
        ("Junior Developer", 1, "Entry-Level"),
        ("Senior Data Scientist", 5, "Senior"),
        ("Staff Engineer", 8, "Staff"),
        ("Principal Engineer", 10, "Principal"),
        ("Engineering Manager", 8, "Manager"),
        ("Software Engineer II", 3, "Mid-Level"),
        ("Data Analyst", None, "Unknown")
    ]
)
def test_seniority(title, experience, expected):
    result = classify_seniority(title, experience, False)
    assert result[0] == expected


@pytest.mark.parametrize(
    "location, expected",
    [
        ("Remote - USA", "Remote"),
        ("Hybrid - Bengaluru", "Hybrid"),
        ("In-Office", "On-site"),
        ("Remote or Hybrid", "Multiple"),
        ("Bengaluru", "Unknown"),
        ("Unknown", "Unknown")
    ]
)
def test_work_mode(location, expected):
    assert classify_work_mode(location) == expected


def test_enriched_dataset():
    df = pd.read_csv("data/processed/enriched_jobs.csv")

    assert not df.empty

    assert df.duplicated(
        subset=["company", "job_id"]
    ).sum() == 0


def test_required_features():
    df = pd.read_csv("data/processed/enriched_jobs.csv")

    required = {
        "description",
        "word_count",
        "character_count",
        "experience_min",
        "experience_max",
        "experience_mentions",
        "experience_review",
        "experience_evidence",
        "seniority",
        "seniority_source",
        "work_mode"
    }

    assert required.issubset(df.columns)


def test_experience_range():
    df = pd.read_csv("data/processed/enriched_jobs.csv")

    valid = df.dropna(
        subset=["experience_min", "experience_max"]
    )

    assert (
        valid["experience_min"] <= valid["experience_max"]
    ).all()


def test_description_quality():
    df = pd.read_csv("data/processed/enriched_jobs.csv")

    assert df["description"].notna().all()
    assert (df["word_count"] > 0).all()


def test_open_ended_experience():
    result = extract_experience(
        "3-8+ years of related experience"
    )
    assert result[0] == 3
    assert result[1] is None


def test_chief_of_staff():
    result = classify_seniority(
        "Chief of Staff, CTO", 5, False
    )
    assert result[0] == "Unknown"


def test_multiple_requirements_fallback():
    result = classify_seniority(
        "Data Analyst", 7, True
    )
    assert result[0] == "Unknown"
