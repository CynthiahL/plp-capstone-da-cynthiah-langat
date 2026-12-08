-- Query 1 (JOIN): Latest state-level cumulative cases, deaths, CFR, total tests, and vaccine doses (1 row per State/UT)
WITH latest_cases AS (
    SELECT state, MAX(Confirmed) AS total_confirmed, MAX(Cured) AS total_cured, MAX(Deaths) AS total_deaths
    FROM cases
    GROUP BY state
),
latest_tests AS (
    SELECT state, MAX(TotalSamples) AS total_samples
    FROM testing
    GROUP BY state
),
latest_vax AS (
    SELECT state, MAX(total_doses) AS total_doses, MAX(first_dose) AS first_dose, MAX(second_dose) AS second_dose
    FROM vaccines
    GROUP BY state
)
SELECT
    s.state,
    lc.total_confirmed,
    lc.total_cured,
    lc.total_deaths,
    ROUND(100.0 * lc.total_deaths / NULLIF(lc.total_confirmed, 0), 2) AS cfr_pct,
    ROUND(100.0 * lc.total_cured / NULLIF(lc.total_confirmed, 0), 2) AS recovery_rate_pct,
    lt.total_samples,
    lv.total_doses,
    lv.first_dose,
    lv.second_dose,
    ROUND(100.0 * lv.second_dose / NULLIF(lv.total_doses, 0), 2) AS second_dose_share_pct
FROM states s
JOIN latest_cases lc ON s.state = lc.state
LEFT JOIN latest_tests lt ON s.state = lt.state
LEFT JOIN latest_vax lv ON s.state = lv.state
ORDER BY lc.total_confirmed DESC;

-- Query 2 (GROUP BY + HAVING): High-burden states (>500,000 confirmed cases) with Case Fatality Rate above 1.2%
SELECT
    state,
    MAX(Confirmed) AS total_confirmed,
    MAX(Deaths) AS total_deaths,
    ROUND(100.0 * MAX(Deaths) / NULLIF(MAX(Confirmed), 0), 2) AS cfr_pct
FROM cases
GROUP BY state
HAVING MAX(Confirmed) > 500000
   AND (100.0 * MAX(Deaths) / NULLIF(MAX(Confirmed), 0)) > 1.2
ORDER BY cfr_pct DESC;

-- Query 3 (Window Function - LAG): Monthly national new cases and month-over-month % growth across waves
WITH monthly_india AS (
    SELECT
        SUBSTR(date, 1, 7) AS yr_month,
        SUM(daily_confirmed) AS new_cases,
        SUM(daily_deaths) AS new_deaths
    FROM cases
    GROUP BY SUBSTR(date, 1, 7)
)
SELECT
    yr_month,
    new_cases,
    new_deaths,
    LAG(new_cases) OVER (ORDER BY yr_month) AS prev_month_cases,
    ROUND(
        100.0 * (new_cases - LAG(new_cases) OVER (ORDER BY yr_month))
        / NULLIF(LAG(new_cases) OVER (ORDER BY yr_month), 0),
        1
    ) AS mom_growth_pct
FROM monthly_india
ORDER BY yr_month;

-- Query 4 (Window Function - RANK & Share of Total): Top 10 states by total vaccine doses and national share (%)
WITH state_vax AS (
    SELECT
        state,
        MAX(total_doses) AS total_doses,
        MAX(first_dose) AS first_dose,
        MAX(second_dose) AS second_dose
    FROM vaccines
    GROUP BY state
)
SELECT
    RANK() OVER (ORDER BY total_doses DESC) AS dose_rank,
    state,
    total_doses,
    ROUND(100.0 * total_doses / SUM(total_doses) OVER (), 2) AS national_dose_share_pct,
    ROUND(100.0 * second_dose / NULLIF(total_doses, 0), 1) AS second_dose_pct
FROM state_vax
ORDER BY dose_rank
LIMIT 10;

-- Query 5 (JOIN + Aggregation): Vaccine brand mix (CoviShield, Covaxin, Sputnik V) across top 10 vaccinated states
SELECT
    v.state,
    MAX(v.total_doses) AS total_doses,
    ROUND(100.0 * MAX(v.covishield_doses) / NULLIF(MAX(v.total_doses), 0), 1) AS covishield_pct,
    ROUND(100.0 * MAX(v.covaxin_doses) / NULLIF(MAX(v.total_doses), 0), 1) AS covaxin_pct,
    ROUND(100.0 * MAX(v.sputnik_doses) / NULLIF(MAX(v.total_doses), 0), 2) AS sputnik_pct
FROM vaccines v
JOIN states s ON v.state = s.state
GROUP BY v.state
ORDER BY total_doses DESC
LIMIT 10;
