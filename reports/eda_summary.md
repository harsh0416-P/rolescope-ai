# RoleScope AI — Exploratory Data Analysis

## 1. Objective

Analyze job listings across five technology companies
to understand hiring patterns, geographical distribution,
work arrangements and Data & AI career opportunities.

## 2. Dataset Overview

| Metric | Value |
|---|---:|
| Total Listings | 1,717 |
| Companies | 5 |
| Unique Job Titles | 1,539 |
| Unique Location Labels | 326 |
| Missing Values | 0 |
| Duplicate Records | 0 |
| Unknown Locations | 21 |

## 3. Company Analysis

![Company Distribution](figures/company_distribution.png)

- Stripe leads with 727 listings (42.34%).
- Cloudflare follows with 546 listings (31.80%).
- Together, these companies represent 74.14% of listings.
- Company concentration introduces sampling bias.

## 4. Location Analysis

![Top Locations](figures/top_locations.png)

- 53 listings matched India-related keywords.
- 47 listings mentioned Bengaluru or Bangalore.
- Stripe contributed 46 Bengaluru-related listings.
- Location labels mix geography and work arrangements.

## 5. Work Mode Analysis

![Work Modes](figures/work_mode_distribution.png)

| Work Mode | Matches |
|---|---:|
| Hybrid | 425 |
| Remote | 320 |
| Office | 63 |
| Unclassified | 916 |

Seven listings matched multiple work modes.
Work mode categories are therefore overlapping.

## 6. Data and AI Roles

![Role Distribution](figures/role_distribution.png)

| Role | Listings |
|---|---:|
| ML Engineer | 28 |
| Data Scientist | 13 |
| Data Engineer | 7 |
| Data Analyst | 5 |
| AI Engineer | 2 |
| Business Analyst | 1 |

- 56 listings matched the selected role patterns.
- ML Engineering represents 50% of matched listings.
- Airbnb leads with 19 matching positions.

## 7. Business Recommendations

1. Expand company coverage to reduce sampling bias.
2. Separate geographical locations from work modes.
3. Introduce NLP-based job title classification.
4. Extract technical skills from job descriptions.
5. Collect historical snapshots to measure hiring trends.

## 8. Limitations

- Only five companies are represented.
- Keyword matching may miss relevant positions.
- Job listings do not represent confirmed hires.
- A single snapshot cannot establish hiring growth.
- Unknown location placeholders remain in the dataset.

## 9. Technology Stack

- Python
- Pandas
- Matplotlib
- Seaborn
- Regular Expressions

## Author

Harsh Sanchaniya
