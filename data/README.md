# Dataset Documentation — COVID-19 in India Surveillance & Vaccination

## 1. Source, Licence & Date Accessed
* **Dataset:** COVID-19 in India (`covid_19_india.csv`, `StatewiseTestingDetails.csv`, `covid_vaccine_statewise.csv`)
* **Primary Sources:** Ministry of Health and Family Welfare (MoHFW), Government of India, and Indian Council of Medical Research (ICMR), compiled via Kaggle (*COVID-19 in India* dataset).
* **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0) / Open Government Data Licence – India.
* **Date Accessed:** December 7, 2026.

## 2. Table Grain & Key Fields

| File | Grain | Primary Key | Fields Used |
| :--- | :--- | :--- | :--- |
| `covid_19_india.csv` | One row per Indian State/UT per calendar date | `(state, date)` | `Date`, `State/UnionTerritory`, `Cured`, `Deaths`, `Confirmed` |
| `StatewiseTestingDetails.csv` | One row per Indian State/UT per calendar date | `(state, date)` | `Date`, `State`, `TotalSamples`, `Negative`, `Positive` |
| `covid_vaccine_statewise.csv` | One row per Indian State/UT per reporting date | `(state, date)` | `Updated On`, `State`, `Total Doses Administered`, `First Dose Administered`, `Second Dose Administered`, `Covaxin`, `CoviShield`, `Male/Female/Transgender Doses` |

## 3. Ethics and Privacy Statement (Section 3.23)
* **Personal or Sensitive Fields:** None of the three source tables contain direct personally identifiable information (PII) such as patient names, Aadhaar numbers, phone numbers, residential addresses, or individual medical record IDs. The `covid_vaccine_statewise.csv` table contains demographic breakdowns by sex (`Male`, `Female`, `Transgender`) and age bracket (`18-44`, `45-60`, `60+`), which are health-related sensitive attributes when disaggregated to small populations.
* **Removal & Pseudonymisation:** Unassigned/reassignment tracking rows (`"Cases being reassigned to states"`, `"Unassigned"`) and national summary rows (`"India"`) were removed during cleaning, and all outputs remain strictly aggregated at the State/Union Territory level.
* **Re-Identification Prevention:** Because every metric in `india_covid.db`, the Looker Studio dashboard, and `stakeholder_summary.xlsx` represents cumulative state-level counts across populations of hundreds of thousands to tens of millions, individual citizens cannot be singled out or re-identified from any published output.
