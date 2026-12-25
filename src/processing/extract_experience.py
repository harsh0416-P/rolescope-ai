import re
import pandas as pd
from pathlib import Path


INPUT_FILE = Path(
    "data/processed/jobs_with_descriptions.csv"
)

OUTPUT_FILE = Path(
    "data/processed/jobs_with_experience.csv"
)


PATTERN = re.compile(
    r"(?<![\w.,\u2013\u2014-])"
    r"(\d{1,2})"
    r"(?:\s*(?:[-\u2013\u2014]|to)\s*(\d{1,2}))?"
    r"\s*\+?\s*(?:years?|yrs?)\b"
    r"[\u2019']?\s+(?:of\s+)?"
    r"(?:(?:[\w/-]+)\s+){0,5}?"
    r"experience\b",
    re.IGNORECASE
)


def extract_experience(text):

    if not isinstance(text, str):
        return None, None, 0, None

    matches = list(PATTERN.finditer(text))

    if not matches:
        return None, None, 0, None

    first = matches[0]

    minimum = int(first.group(1))

    maximum = (
        int(first.group(2))
        if first.group(2) and "+" not in first.group(0)
        else None
    )

    evidence = " | ".join(
        match.group(0) for match in matches
    )

    return minimum, maximum, len(matches), evidence


def main():

    df = pd.read_csv(INPUT_FILE)

    results = df["description"].apply(
        extract_experience
    )

    columns = [
        "experience_min",
        "experience_max",
        "experience_mentions",
        "experience_evidence"
    ]

    df[columns] = pd.DataFrame(
        results.tolist(),
        index=df.index
    )

    df["experience_min"] = (
        df["experience_min"].astype("Int64")
    )

    df["experience_max"] = (
        df["experience_max"].astype("Int64")
    )

    df["experience_review"] = (
        df["experience_mentions"] > 1
    )

    df.to_csv(OUTPUT_FILE, index=False)

    detected = df["experience_min"].notna().sum()

    print("\n========== EXPERIENCE ANALYSIS ==========")

    print("Dataset Shape:", df.shape)
    print("Total Jobs:", len(df))
    print("Experience Detected:", detected)
    print("Not Detected:", len(df) - detected)

    print(
        "Detection Coverage:",
        round(detected / len(df) * 100, 2), "%"
    )

    print(
        "Multiple Experience Mentions:",
        df["experience_review"].sum()
    )

    print("\nExperience Distribution:")

    print(
        df["experience_min"]
        .value_counts()
        .sort_index()
    )

    print("\nExperience Statistics:")

    print(
        df["experience_min"]
        .describe()
        .round(2)
    )

    print("\nSample Extracted Results:")

    print(
        df.loc[
            df["experience_min"].notna(),
            [
                "job_title",
                "experience_min",
                "experience_max",
                "experience_evidence"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nSaved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
