import pandas as pd
import re
from pathlib import Path


INPUT_FILE = Path(
    "data/processed/jobs_with_experience.csv"
)

OUTPUT_FILE = Path(
    "data/processed/enriched_jobs.csv"
)


def classify_seniority(title, experience, review):

    title = str(title).lower()

    if "chief of staff" in title:
        return "Unknown", "Insufficient Evidence"

    rules = [
        ("Intern", r"\b(?:intern|internship)\b"),
        ("Executive", r"\b(?:chief|vice president|vp|svp|evp)\b"),
        ("Director", r"\bdirector\b"),
        ("Principal", r"\bprincipal\b"),
        ("Staff", r"\bstaff\b"),
        ("Manager", r"\b(?:engineering manager|manager of|team manager)\b"),
        ("Lead", r"\b(?:lead|team lead)\b"),
        ("Senior", r"\b(?:senior|sr)\b"),
        ("Entry-Level", r"\b(?:junior|jr|new grad|graduate|entry.level)\b"),
        ("Mid-Level", r"\b(?:engineer|analyst|scientist) ii\b")
    ]

    for level, pattern in rules:
        if re.search(pattern, title):
            return level, "Job Title"

    if pd.isna(experience) or review:
        return "Unknown", "Insufficient Evidence"

    if experience <= 2:
        return "Entry-Level", "Experience Estimate"

    if experience <= 5:
        return "Mid-Level", "Experience Estimate"

    return "Senior", "Experience Estimate"


def classify_work_mode(location):

    location = str(location).lower()

    modes = []

    if re.search(r"\bremote\b", location):
        modes.append("Remote")

    if re.search(r"\bhybrid\b", location):
        modes.append("Hybrid")

    if re.search(
        r"\b(?:in.office|on.site|onsite)\b",
        location
    ):
        modes.append("On-site")

    if len(modes) > 1:
        return "Multiple"

    if modes:
        return modes[0]

    return "Unknown"


def main():

    df = pd.read_csv(INPUT_FILE)

    seniority = df.apply(
        lambda row: classify_seniority(
            row["job_title"],
            row["experience_min"],
            row["experience_review"]
        ),
        axis=1
    )

    df[["seniority", "seniority_source"]] = (
        pd.DataFrame(
            seniority.tolist(),
            index=df.index
        )
    )

    df["work_mode"] = df["location"].apply(
        classify_work_mode
    )

    df.to_csv(OUTPUT_FILE, index=False)

    print("\n========== FEATURE ENGINEERING ==========")

    print("Dataset Shape:", df.shape)

    print("\nSeniority Distribution:")

    print(df["seniority"].value_counts())

    print("\nSeniority Classification Source:")

    print(df["seniority_source"].value_counts())

    print("\nWork Mode Distribution:")

    print(df["work_mode"].value_counts())

    print("\nSeniority by Company:")

    print(
        pd.crosstab(
            df["company"],
            df["seniority"]
        ).to_string()
    )

    print("\nWork Mode by Company:")

    print(
        pd.crosstab(
            df["company"],
            df["work_mode"]
        ).to_string()
    )

    print("\nSample Results:")

    print(
        df[
            [
                "job_title",
                "experience_min",
                "seniority",
                "seniority_source",
                "work_mode"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nDuplicate Jobs:")

    print(
        df.duplicated(
            subset=["company", "job_id"]
        ).sum()
    )

    print("\nSaved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
