import numpy as np
import pandas as pd


STATE_NAME_MAP = {
    "Telengana": "Telangana",
    "Bihar****": "Bihar",
    "Madhya Pradesh***": "Madhya Pradesh",
    "Maharashtra***": "Maharashtra",
    "Karanataka": "Karnataka",
    "Dadra and Nagar Haveli": "Dadra and Nagar Haveli and Daman and Diu",
    "Daman and Diu": "Dadra and Nagar Haveli and Daman and Diu",
}

EXCLUDE_STATES = {
    "India",
    "Cases being reassigned to states",
    "Unassigned",
}


def clean_india_covid_data(
    cases_df: pd.DataFrame,
    testing_df: pd.DataFrame,
    vaccine_df: pd.DataFrame,
) -> tuple[dict[str, pd.DataFrame], dict]:
    """
    Audits, standardises, cleans, and enriches the three Indian COVID-19 datasets
    (cases/deaths, statewise testing, and statewise vaccination).

    Returns
    -------
    tuple[dict[str, pd.DataFrame], dict]
        - clean_tables: dict with keys 'cases', 'testing', 'vaccines', and 'states'
        - log: dictionary documenting row counts and fixes at every step
    """
    log = {
        "cases_initial_rows": len(cases_df),
        "testing_initial_rows": len(testing_df),
        "vaccines_initial_rows": len(vaccine_df),
    }

    # --- 1. CLEAN CASES & DEATHS (covid_19_india.csv) ---
    c = cases_df.copy()
    c.columns = [col.strip() for col in c.columns]
    c = c.rename(columns={"State/UnionTerritory": "state", "Date": "date"})
    c["state"] = c["state"].astype("string").str.strip().replace(STATE_NAME_MAP)

    excluded_c = c["state"].isin(EXCLUDE_STATES) | c["state"].isna()
    log["cases_non_state_rows_removed"] = int(excluded_c.sum())
    c = c[~excluded_c].copy()

    c["date"] = pd.to_datetime(c["date"], format="%Y-%m-%d", errors="coerce")
    for col in ["Cured", "Deaths", "Confirmed"]:
        c[col] = pd.to_numeric(c[col], errors="coerce").fillna(0)

    # Deduplicate after merging Dadra & Nagar Haveli + Daman & Diu on the same date
    dups_c = int(c.duplicated(subset=["state", "date"]).sum())
    c = (
        c.groupby(["state", "date"], as_index=False)[["Cured", "Deaths", "Confirmed"]]
        .sum()
        .sort_values(["state", "date"])
        .reset_index(drop=True)
    )
    log["cases_merged_or_dup_rows"] = dups_c

    # Derive daily new cases/deaths and Case Fatality Rate (%)
    c["daily_confirmed"] = c.groupby("state")["Confirmed"].diff().fillna(c["Confirmed"]).clip(lower=0)
    c["daily_deaths"] = c.groupby("state")["Deaths"].diff().fillna(c["Deaths"]).clip(lower=0)
    c["cfr_pct"] = np.where(c["Confirmed"] > 0, (c["Deaths"] / c["Confirmed"]) * 100, 0.0).round(2)
    c["recovery_rate_pct"] = np.where(c["Confirmed"] > 0, (c["Cured"] / c["Confirmed"]) * 100, 0.0).round(2)
    c["date"] = c["date"].dt.strftime("%Y-%m-%d")

    # --- 2. CLEAN TESTING (StatewiseTestingDetails.csv) ---
    t = testing_df.copy()
    t.columns = [col.strip() for col in t.columns]
    t = t.rename(columns={"Date": "date", "State": "state"})
    t["state"] = t["state"].astype("string").str.strip().replace(STATE_NAME_MAP)
    t = t[~t["state"].isin(EXCLUDE_STATES)].copy()
    t["date"] = pd.to_datetime(t["date"], format="%Y-%m-%d", errors="coerce")

    for col in ["TotalSamples", "Negative", "Positive"]:
        t[col] = pd.to_numeric(t[col], errors="coerce")

    log["testing_missing_positive_rows"] = int(t["Positive"].isna().sum())
    dups_t = int(t.duplicated(subset=["state", "date"]).sum())
    t = (
        t.groupby(["state", "date"], as_index=False)[["TotalSamples", "Negative", "Positive"]]
        .max()
        .sort_values(["state", "date"])
        .reset_index(drop=True)
    )
    log["testing_duplicates_removed"] = dups_t
    t["daily_samples"] = t.groupby("state")["TotalSamples"].diff().fillna(t["TotalSamples"]).clip(lower=0)
    t["date"] = t["date"].dt.strftime("%Y-%m-%d")

    # --- 3. CLEAN VACCINATIONS (covid_vaccine_statewise.csv) ---
    v = vaccine_df.copy()
    v.columns = [col.strip() for col in v.columns]
    v = v.rename(columns={
        "Updated On": "date",
        "State": "state",
        "Total Doses Administered": "total_doses",
        "First Dose Administered": "first_dose",
        "Second Dose Administered": "second_dose",
        "Covaxin (Doses Administered)": "covaxin_doses",
        "CoviShield (Doses Administered)": "covishield_doses",
        "Sputnik V (Doses Administered)": "sputnik_doses",
        "Male (Doses Administered)": "male_doses",
        "Female (Doses Administered)": "female_doses",
        "Transgender (Doses Administered)": "transgender_doses",
        "Total Individuals Vaccinated": "individuals_vaccinated",
    })
    v["state"] = v["state"].astype("string").str.strip().replace(STATE_NAME_MAP)

    # Remove national 'India' aggregate rows so state totals do not double-count
    india_rows = v["state"].isin(EXCLUDE_STATES) | v["state"].isna()
    log["vaccines_national_or_excluded_removed"] = int(india_rows.sum())
    v = v[~india_rows].copy()

    # Parse DD/MM/YYYY dates into ISO YYYY-MM-DD
    v["date"] = pd.to_datetime(v["date"], format="%d/%m/%Y", errors="coerce")
    v = v.dropna(subset=["date"]).copy()

    vax_num_cols = [
        "total_doses", "first_dose", "second_dose",
        "covaxin_doses", "covishield_doses", "sputnik_doses",
        "male_doses", "female_doses", "transgender_doses",
        "individuals_vaccinated",
    ]
    for col in vax_num_cols:
        if col in v.columns:
            v[col] = pd.to_numeric(v[col], errors="coerce")

    # Drop trailing empty reporting dates where total_doses is NaN
    empty_vax = v["total_doses"].isna()
    log["vaccines_empty_trailing_rows_removed"] = int(empty_vax.sum())
    v = v[~empty_vax].copy()

    v = v.sort_values(["state", "date"]).drop_duplicates(subset=["state", "date"], keep="last").reset_index(drop=True)
    v["second_dose_share_pct"] = np.where(
        v["total_doses"] > 0, (v["second_dose"] / v["total_doses"]) * 100, 0.0
    ).round(2)
    v["date"] = v["date"].dt.strftime("%Y-%m-%d")

    # --- 4. MASTER STATE DIMENSION TABLE ---
    all_states = sorted(set(c["state"]).union(set(t["state"])).union(set(v["state"])))
    states_dim = pd.DataFrame({"state_id": range(1, len(all_states) + 1), "state": all_states})

    log["cases_final_rows"] = len(c)
    log["testing_final_rows"] = len(t)
    log["vaccines_final_rows"] = len(v)
    log["unique_states_count"] = len(states_dim)

    return {"cases": c, "testing": t, "vaccines": v, "states": states_dim}, log
