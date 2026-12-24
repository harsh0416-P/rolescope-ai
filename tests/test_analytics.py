import runpy
from pathlib import Path

import matplotlib
import pandas as pd
import pytest

matplotlib.use("Agg")

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def analysis(tmp_path_factory):
    import os

    temp = tmp_path_factory.mktemp("analytics")
    folder = temp / "data" / "processed"
    folder.mkdir(parents=True)

    df = pd.DataFrame({
        "job_id": [1, 2, 3, 4, 5],
        "job_title": [
            "Data Analyst",
            "ML Engineer",
            "Data Scientist",
            "Software Engineer",
            "Senior Data Engineer"
        ],
        "company": [
            "Stripe", "Stripe", "Airbnb",
            "Coinbase", "Stripe"
        ],
        "location": [
            "Bengaluru", "Remote - USA",
            "Hybrid", "In-Office", "Unknown"
        ],
        "job_url": [f"https://example.com/{i}" for i in range(5)],
        "updated_at": ["2026-12-24"] * 5
    })

    df.to_csv(folder / "clean_jobs.csv", index=False)

    original = Path.cwd()

    try:
        os.chdir(temp)
        result = runpy.run_path(
            str(ROOT / "src/analytics/explore_jobs.py")
        )
        result["chart_folder"] = temp / "reports" / "figures"
        return result
    finally:
        os.chdir(original)


def test_company_count(analysis):
    assert analysis["company_counts"]["Stripe"] == 3


def test_company_percentage(analysis):
    assert analysis["company_percentage"]["Stripe"] == 60


def test_remote_jobs(analysis):
    assert analysis["remote"].sum() == 1


def test_hybrid_jobs(analysis):
    assert analysis["hybrid"].sum() == 1


def test_office_jobs(analysis):
    assert analysis["office"].sum() == 1


def test_bengaluru_jobs(analysis):
    assert analysis["bengaluru"].sum() == 1


def test_unknown_locations(analysis):
    assert analysis["unknown"].sum() == 1


def test_role_matching(analysis):
    assert len(analysis["data_jobs"]) == 4


def test_ml_engineer(analysis):
    assert analysis["role_analysis"]["ML Engineer"] == 1


def test_chart_generation(analysis):
    folder = analysis["chart_folder"]

    expected = [
        "company_distribution.png",
        "top_locations.png",
        "work_mode_distribution.png",
        "role_distribution.png"
    ]

    for filename in expected:
        assert (folder / filename).stat().st_size > 0
