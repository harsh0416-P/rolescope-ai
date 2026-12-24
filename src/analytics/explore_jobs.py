import pandas as pd

df = pd.read_csv("data/processed/clean_jobs.csv")

print(df.head())
print("Dataset Shape:", df.shape)
print("Data Types:\n", df.dtypes)
print("Missing Values:\n", df.isnull().sum())
print("Duplicates:", df.duplicated().sum())
print("Unique Companies:", df["company"].nunique())
print("Unique Locations:", df["location"].nunique())
print("Unique Job Titles:", df["job_title"].nunique())

# Task 2 - Company Analysis

print("\n========== COMPANY ANALYSIS ==========")

company_counts = df["company"].value_counts()

company_percentage = (
    df["company"].value_counts(normalize=True) * 100
).round(2)

company_analysis = pd.DataFrame({
    "Total Jobs": company_counts,
    "Percentage": company_percentage
})

print(company_analysis)

print("\nHighest Listings:", company_counts.idxmax())
print("Lowest Listings:", company_counts.idxmin())


# Task 3 - Location Analysis

print("\n========== LOCATION ANALYSIS ==========")

location = df["location"]

print("\nTop 10 Locations:")
print(location.value_counts().head(10))

remote = location.str.contains("remote", case=False, na=False)
hybrid = location.str.contains("hybrid", case=False, na=False)
office = location.str.contains("in-office|on-site|onsite", case=False, na=False)

india = location.str.contains(
    r"\b(?:India|Bengaluru|Bangalore|Mumbai|Delhi|Hyderabad|Chennai|Pune|Gurugram|Gurgaon|Noida|Kolkata)\b",
    case=False, na=False
)

bengaluru = location.str.contains(
    "Bengaluru|Bangalore", case=False, na=False
)

unknown = location.str.lower().eq("unknown")

print("\nRemote Jobs:", remote.sum())
print("Hybrid Jobs:", hybrid.sum())
print("Office Jobs:", office.sum())
print("India-related Jobs:", india.sum())
print("Bengaluru Jobs:", bengaluru.sum())
print("Unknown Locations:", unknown.sum())

print("\nBengaluru Jobs by Company:")
print(df.loc[bengaluru, "company"].value_counts())



# Task 4 - Job Role Analysis

print("\n========== JOB ROLE ANALYSIS ==========")

roles = {
    "Data Analyst": r"\bdata analysts?\b",
    "Data Scientist": r"\bdata scientists?\b",
    "Data Engineer": r"\bdata engineers?\b",
    "AI Engineer": r"\b(?:AI|artificial intelligence) engineers?\b",
    "ML Engineer": r"\b(?:machine learning|ML) engineers?\b",
    "Business Analyst": r"\bbusiness analysts?\b"
}

role_counts = {}

for role, pattern in roles.items():
    matches = df["job_title"].str.contains(
        pattern, case=False, na=False
    )
    role_counts[role] = matches.sum()

role_analysis = pd.Series(role_counts).sort_values(
    ascending=False
)

print("\nJob Distribution by Role:")
print(role_analysis)

combined_pattern = "|".join(roles.values())

data_jobs = df[
    df["job_title"].str.contains(
        combined_pattern, case=False, na=False
    )
]

print("\nTotal Matching Jobs:", len(data_jobs))

print("\nMatching Jobs by Company:")
print(data_jobs["company"].value_counts())

print("\nTop 10 Job Titles:")
print(df["job_title"].value_counts().head(10))


# Task 5 - Data Visualization

import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

output_dir = Path("reports/figures")
output_dir.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

def create_chart(data, title, filename, color):

    fig, ax = plt.subplots(figsize=(11, 6))

    data = data.sort_values()

    bars = ax.barh(
        data.index,
        data.values,
        color=color,
        height=0.6
    )

    ax.bar_label(bars, padding=5, fontsize=11)

    ax.set_title(title, fontsize=16,
                 fontweight="bold", pad=20)

    ax.set_xlabel("Number of Job Listings")

    ax.set_xlim(0, max(data.max() * 1.15, 1))

    ax.grid(axis="y", visible=False)

    sns.despine()

    plt.tight_layout()

    plt.savefig(
        output_dir / filename,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("Chart saved:", filename)


# Chart 1 - Company Distribution

create_chart(
    company_counts,
    "Job Listings by Company",
    "company_distribution.png",
    "#2563EB"
)


# Chart 2 - Top 10 Location Labels

create_chart(
    location.value_counts().head(10),
    "Top 10 Location Labels",
    "top_locations.png",
    "#0D9488"
)


# Chart 3 - Work Mode

work_modes = pd.Series({
    "Remote": remote.sum(),
    "Hybrid": hybrid.sum(),
    "Office": office.sum(),
    "Unclassified": (~(remote | hybrid | office)).sum()
})

create_chart(
    work_modes,
    "Work Mode Keyword Matches",
    "work_mode_distribution.png",
    "#7C3AED"
)


# Chart 4 - Data and AI Roles

create_chart(
    role_analysis,
    "Data and AI Job Listings by Role",
    "role_distribution.png",
    "#EA580C"
)

print("\nAll visualizations generated successfully!")

