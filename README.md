# plp-capstone-da-cynthiah-langat
# India COVID-19 Surveillance, Testing & Vaccination Analysis

**Author:** Cynthiah Lang'at 
**Track:** Data Analytics Capstone — Public Health & Epidemiology  
**Date:** 7th December 2026  

---

## 1. Business / Policy Problem
Public-health leaders at India's National COVID-19 Response Taskforce must allocate limited diagnostic testing capacity, hospital resources, and second-dose vaccination outreach teams across 36 States and Union Territories. Using official MoHFW and ICMR records, this project answers five analytical questions:
1. Which states bear the highest cumulative case burden and Case Fatality Rates (CFR)?
2. How did monthly case and mortality waves evolve across 2020–2021?
3. How strongly does diagnostic testing intensity correlate with confirmed case detection?
4. How do total vaccine doses, second-dose completion shares, and vaccine brands vary across states?
5. Does state-level CFR differ significantly between states above vs. below the median second-dose completion share?

---

## 2. Key Findings
* **National Totals (36 States/UTs):** **32,241,029 confirmed cases**, **432,686 deaths** (**1.34% CFR**), **97.46% recovery rate**, **524,012,860 samples tested**, and **509,780,506 vaccine doses administered** (**22.1% second-dose share**).
* **High-Burden Mortality Hotspots:** 10 states exceeded 500,000 cases with CFRs > 1.2%, topped by **Punjab (2.72% CFR)**, **Maharashtra (2.11% CFR)**, and **Delhi (1.74% CFR)** vs. **Kerala (0.50% CFR)**.
* **Testing Drives Case Detection:** Diagnostic samples tested strongly correlate with confirmed cases (Spearman \(\rho = 0.931\), \(p = 2.15 \times 10^{-16}\)).
* **Second-Dose Lag & Brand Mix:** Second-dose completion lags in **Uttar Pradesh (15.6%)**, **Bihar (16.1%)**, and **Madhya Pradesh (16.2%)** vs. **West Bengal (28.2%)**, while **CoviShield** supplies **83.8%–89.5%** of doses across the top 10 states.
* **Hypothesis Test Result:** Above-median second-dose states (`>= 22.80%`) had a lower median CFR (**1.10%** vs. **1.34%**), though the difference was not statistically significant at \(\alpha = 0.05\) (Mann-Whitney \(U = 210.0\), \(p = 0.1325\)) due to testing and demographic confounding.

---

## 3. Tools & Technologies
* **Python (`pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn`, `openpyxl`):** Six-dimension data quality audit, cleaning pipeline, EDA, hypothesis testing, and Excel reporting.
* **SQLite (`sqlite3`):** Normalized database (`states`, `cases`, `testing`, `vaccines`) and analytical SQL (`JOIN`, `GROUP BY ... HAVING`, `LAG`, `RANK`).
* **Looker Studio & Excel:** Interactive executive dashboard and filterable stakeholder summary workbook (`reports/stakeholder_summary.xlsx`).

---

## 4. Repository Structure

```text
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md
│   ├── covid_19_india.csv
│   ├── StatewiseTestingDetails.csv
│   └── covid_vaccine_statewise.csv
├── src/
│   └── cleaning.py
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
├── sql/
│   └── queries.sql
└── reports/
    ├── executive_summary.md
    ├── dashboard.png
    ├── stakeholder_summary.xlsx
    └── slides.pdf
```

---

## 5. How to Run
1. **Clone the repository and install dependencies:**
   ```bash
   git clone https://github.com<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   pip install -r requirements.txt
   ```
2. **Run the notebooks in order (top-to-bottom):**
   * `notebooks/01_cleaning.ipynb`: Audits raw datasets across 6 quality dimensions, runs `clean_india_covid_data()` from `src/cleaning.py`, and creates `data/india_covid.db`.
   * `notebooks/02_eda.ipynb`: Generates univariate, bivariate, and segmentation charts in `figures/`.
   * `notebooks/03_analysis.ipynb`: Runs all queries in `sql/queries.sql` via `pd.read_sql`, outputs the KPI scorecard and hypothesis tests, and exports `reports/stakeholder_summary.xlsx`.

---

## 6. Interactive Dashboard
* **Live Looker Studio Dashboard:** [India COVID-19 Surveillance & Vaccination Dashboard]([https://google.com](https://datastudio.google.com/reporting/56fa8333-7a64-4a63-bb90-c0005b44028f))

![India COVID-19 Looker Studio Dashboard](reports/dashboard.png)
