# Healthcare Exploratory Data Analysis — Medical Appointment No Shows

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Pandas](https://img.shields.io/badge/Pandas-2.x-150458) ![Seaborn](https://img.shields.io/badge/Seaborn-0.13-4c72b0) ![SciPy](https://img.shields.io/badge/SciPy-stats-8caae6) ![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626)

**Elevate Labs · Data Analyst Internship · Task 5 — Exploratory Data Analysis**  
**Author:** Darshan R N

## Project Overview
End-to-end exploratory analysis of **110,521 appointments** from **62,298 patients** (29 Apr 2016 – 08 Jun 2016): data validation, feature engineering, 36 charts, correlation, outlier and skewness analysis, and exploratory hypothesis tests. The dataset was **cleaned previously in Task 1 and reused here for Task 5**.

## Business Problem
Missed appointments waste clinic capacity. This project identifies where non-attendance concentrates so that scheduling and reminder strategies can be targeted and tested.

## Objectives
- Validate data quality and engineer features.
- Explore univariate, bivariate, time-series and multivariate patterns.
- Quantify associations with effect sizes and highlight confounding.
- Give recommendations proportionate to the evidence.

## Dataset
Source: [Kaggle — Medical Appointment No Shows](https://www.kaggle.com/datasets/joniarroba/noshowappointments).  
Raw file: 110,527 rows × 14 columns. After cleaning: **110,521 rows × 15 columns** (6 impossible rows removed: 1 negative age, 5 appointments dated before booking; `waiting_days` added).

> **Licence note:** I could not confirm the dataset's redistribution terms from the Kaggle page. Check the licence there before making this repository public. If unsure, delete `data/` and add `data/*.csv` to `.gitignore`, then download the file yourself and run `python clean_data.py <raw.csv>`.

### Data Dictionary
| Column | Meaning |
|---|---|
| patient_id | Anonymised patient ID (string) |
| appointment_id | Unique appointment ID (string) |
| gender | F / M |
| scheduled_day | Booking date-time |
| appointment_day | Appointment date |
| age | Age in years |
| neighbourhood | Clinic neighbourhood |
| scholarship | 1 = enrolled in welfare programme |
| hypertension, diabetes, alcoholism | 1 = recorded |
| handicap | Count of disabilities (0–4) |
| sms_received | 1 = SMS sent |
| no_show | Yes = missed, No = attended |
| waiting_days | Days from booking to appointment |

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy, Jupyter, VS Code, Git/GitHub (all free and open source).

## EDA Methodology
Load → validate → prepare → engineer features → describe → univariate → bivariate → time series → multivariate → correlation → outliers → skewness → hypothesis tests → findings and recommendations.

## Data Quality Assessment
0 missing values, 0 duplicate rows, 0 duplicate appointment IDs, 0 negative ages or waiting days, 0 unexpected labels. 7 ages above 100 were kept as plausible.

## Feature Engineering
`age_group`, `waiting_period_group`, `appointment_year/month/month_name/weekday`, `scheduled_weekday`, `no_show_flag` (Yes→1, No→0), `health_condition_count`.

## Healthcare KPIs
| KPI | Value |
|---|---|
| Total appointments | 110,521 |
| Unique patients | 62,298 |
| Attended | 88,207 |
| Missed | 22,314 |
| Attendance rate | 79.81% |
| No-show rate | 20.19% |
| Mean / median age | 37.09 / 37 |
| Mean / median waiting days | 10.18 / 4 |

## Analysis Summary
**Univariate:** 11 charts (attendance, gender, age, waiting days, SMS, conditions, neighbourhoods).  
**Bivariate:** 14 charts of no-show rate by group, always with group sizes.

| age_group | appointments | missed | no_show_rate_% |
|---|---|---|---|
| 0-12 Children | 21,035 | 4,306 | 20.47 |
| 13-19 Teenagers | 9,374 | 2,433 | 25.95 |
| 20-35 Young Adults | 22,591 | 5,358 | 23.72 |
| 36-50 Adults | 22,099 | 4,491 | 20.32 |
| 51-65 Middle-Aged | 22,122 | 3,661 | 16.55 |
| 66+ Seniors | 13,300 | 2,065 | 15.53 |

| waiting_period_group | appointments | missed | no_show_rate_% |
|---|---|---|---|
| Same Day | 38,562 | 1,792 | 4.65 |
| 1-7 Days | 32,185 | 7,772 | 24.15 |
| 8-14 Days | 12,025 | 3,664 | 30.47 |
| 15-30 Days | 17,371 | 5,661 | 32.59 |
| 30+ Days | 10,378 | 3,425 | 33.0 |

**Time series:** dates cover under seven weeks and months are partial, so no seasonal or long-term trend is claimed.  
**Multivariate and correlation:** weak linear associations with no-show (largest with no-show: waiting days r = 0.186); waiting days highest. Maximum VIF = 1.53.  
**Skewness:** age 0.12 (symmetric); waiting days 2.67 → 0.23 after `log1p`.

### Statistical Findings (exploratory, Holm-adjusted)
| Variable | Test | Adj. p | Effect size |
|---|---|---|---|
| Gender | Chi-square | 0.339 | Cramer's V 0.004 |
| SMS received | Chi-square | <0.0001 | Cramer's V 0.127 |
| Hypertension | Chi-square | <0.0001 | Cramer's V 0.036 |
| Diabetes | Chi-square | <0.0001 | Cramer's V 0.015 |
| Alcoholism | Chi-square | 0.952 | Cramer's V 0.000 |
| Any disability | Chi-square | 0.037 | Cramer's V 0.008 |
| Scholarship | Chi-square | <0.0001 | Cramer's V 0.029 |
| Waiting days | Mann-Whitney U | <0.0001 | Rank-biserial 0.397 |

Patients repeat across rows, so independence is violated; a first-appointment-per-patient sensitivity check is in the notebook. SMS adjusted for waiting group: Mantel–Haenszel OR **0.82** (crude 1.90).

## Selected Visualizations
![Attendance](visualizations/01_attendance_distribution.png)
![Waiting period](visualizations/14_noshow_waiting.png)
![Age group](visualizations/13_noshow_age_group.png)
![SMS and waiting](visualizations/35_sms_waiting_heatmap.png)
![Correlation](visualizations/correlation_heatmap.png)
![Pairplot](visualizations/pairplot.png)

## Key Business Insights
1. **Overall attendance** — 88,207 of 110,521 attended (79.81%).
2. **No-show burden** — 22,314 missed (20.19%).
3. **Waiting time is the clearest signal** — Same day 4.65% vs 15-30 days 32.59% and 30+ days 33.0%.
4. **Young people miss more** — Teenagers 25.95%, young adults 23.72%, seniors 15.53%.
5. **Gender gap is negligible** — F 20.31%, M 19.96%.
6. **SMS crude comparison is misleading** — SMS 27.57% vs none 16.7%; adjusted odds ratio 0.82 (crude 1.90).
7. **Hypertension linked to better attendance** — 17.3% with vs 20.9% without.
8. **Welfare enrolment linked to more no-shows** — 23.74% enrolled vs 19.8% not.
9. **Demand concentration** — JARDIM CAMBURI has 7,717; top 10 areas hold 36.7%.
10. **Neighbourhood rates vary** — 14.56% to 28.92% among n≥100.
11. **Weekday pattern is modest** — Monday-Friday rates 19.35% to 21.23%.
12. **Monthly coverage is partial** — Apr: 3,235 on 1 date, 19.6% no-show, May: 80,836 on 20 dates, 20.8% no-show, Jun: 26,450 on 6 dates, 18.5% no-show.
13. **Age profile** — Median 37; 22,591 appointments in 20-35 Young Adults.
14. **Waits are highly skewed** — Median 4, mean 10.18, maximum 179, skew 2.67.
15. **Correlations are weak** — Largest with no-show: waiting days r=0.186.
16. **Repeat patients** — 24,378 patients have more than one appointment; maximum 88.
17. **Anomalies** — Cleaning removed 6 impossible rows; 7 ages above 100; disability is coded 0-4.

## Recommendations
1. **Shorten booking lead time where possible.** No-show rises from 4.65% same day to 32.59% at 15-30 days. Pilot more same-week slots.
2. **Add confirmation steps for long waits.** For bookings over 7 days, pilot a confirm-or-release message a few days before.
3. **Test SMS reminders with a controlled experiment.** Adjusted association favours SMS (OR 0.82) but is not causal. Randomise timing and content.
4. **Pilot age-tailored outreach.** Teenagers and young adults exceed 23.72% no-show.
5. **Offer barrier support to welfare-enrolled patients.** 23.74% vs 19.8%. Survey transport and work-hour barriers first.
6. **Start neighbourhood pilots.** Begin with SANTOS DUMONT, SANTA CECÍLIA, SANTA CLARA, after checking waits and age mix.
7. **Use cautious risk prioritisation.** Combine lead time, age and past attendance to offer extra help, never to deny or deprioritise care.
8. **Manage slot release and waitlists.** With 20.19% missed, keep a short-notice waitlist. Test overbooking carefully.
9. **Monitor KPIs monthly.** Track no-show rate by waiting band, age group and neighbourhood, with sample sizes.
10. **Improve data capture.** Record cancellations, SMS send time, appointment type and distance.

## Limitations
- Observational data: associations are not causes.
- Appointments span only 29 Apr to 08 Jun 2016.
- Repeated patients violate independence; tests are exploratory.
- No appointment time, type, distance, cancellation or SMS-timing fields.
- Results come from one Brazilian dataset and may not transfer.
- Subgroup rates with small samples are unstable.
- Analysis is mostly unadjusted apart from the SMS stratification.

## Repository Structure
```
Elevate-Labs-Task-5-Healthcare-EDA/
├── data/ (medical_appointments_cleaned.csv, cleaning_log.csv)
├── visualizations/ (38 PNG charts, 300 DPI)
├── report/Task_5_EDA_Report.pdf
├── Task_5_Healthcare_EDA.ipynb
├── clean_data.py
├── README.md · requirements.txt · .gitignore
```

## Installation
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Run the Notebook
Open `Task_5_Healthcare_EDA.ipynb` in VS Code or Jupyter from the project root and choose **Run All**. In Google Colab, upload the notebook and, when prompted, the CSV. To rebuild the CSV from the raw Kaggle file: `python clean_data.py KaggleV2-May-2016.csv`.

## Key Learnings
Compare rates, not counts; check confounders (the SMS result reverses after adjustment); report effect sizes alongside p-values; avoid trend claims from short windows.

## Future Enhancements
Predictive model with a patient-grouped or time-based split, richer appointment data (type, distance, cancellations), and a randomised reminder experiment.

## Author
**Darshan R N** — Data Analyst Intern, Elevate Labs.
# Elevate-Labs-Task-5-Healthcare-EDA
# Elevate-Labs-Task-5-Healthcare-EDA
