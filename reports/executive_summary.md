# Executive Summary: India COVID-19 Surveillance, Testing & Vaccination Analysis

**Prepared for:** Director of Public Health & National COVID-19 Response Taskforce  
**Prepared by:** Data Analytics Team  
**Date:** December 2026  

---

## Big Idea
Across India's 36 States and Union Territories, **32.24 million confirmed cases** and **432,686 deaths (1.34% national CFR)** were recorded alongside **509.78 million vaccine doses administered**, yet mortality and immunization gaps remain sharply uneven. Ten high-burden states (`>500,000` cases) exceed a **1.2% Case Fatality Rate**—led by **Punjab (2.72% CFR)** and **Maharashtra (2.11% CFR)**—while second-dose completion lags in populous northern states such as **Uttar Pradesh (15.6%)**, **Bihar (16.1%)**, and **Madhya Pradesh (16.2%)** compared to **West Bengal (28.2%)** and **Kerala (29.1%)**. Prioritizing second-dose outreach and per-capita diagnostic testing in high-CFR, low-completion states offers the highest immediate reduction in severe mortality ahead of future surges.

---

## Key Findings
1. **National Epidemiological & Immunization Baseline:** Across all 36 States/UTs, India recorded **32,241,029 confirmed cases**, **432,686 deaths** (**1.34% CFR**), and a **97.46% recovery rate**, supported by **524,012,860 diagnostic samples tested** and **509,780,506 vaccine doses administered** (**22.1% second-dose share**).
2. **Ten High-Burden Mortality Hotspots:** Ten states exceeded 500,000 cases with CFRs above 1.2%, led by **Punjab (2.72% CFR; 16,322 deaths)**, **Maharashtra (2.11% CFR; 134,201 deaths)**, and **Delhi (1.74% CFR; 25,068 deaths)**—whereas **Kerala (3.59M cases; 0.50% CFR)** and **Andhra Pradesh (1.99M cases; 0.68% CFR)** maintained markedly lower fatality rates.
3. **Diagnostic Testing Strongly Drives Case Detection:** Spearman rank correlation reveals a very strong, statistically significant positive relationship between cumulative samples tested and confirmed cases ($\rho = 0.931$, **$p = 2.15 \times 10^{-16}$**), confirming that lower reported caseloads in under-tested states reflect surveillance constraints rather than absence of transmission.
4. **Second-Dose Completion Lag in High-Volume States:** While **Uttar Pradesh (54.45M doses; 10.68% national share)** and **Maharashtra (47.15M doses; 9.25%)** led total doses delivered, second-dose share lagged in **Uttar Pradesh (15.6%)**, **Bihar (16.1%)**, and **Madhya Pradesh (16.2%)** versus **West Bengal (28.2%)** and **Kerala (29.1%)**.
5. **Cross-State CFR vs. Second-Dose Hypothesis Test:** States above the median second-dose threshold (`>= 22.80%`, `n=18`) recorded a lower median CFR (**1.10%**) than states below the median (**1.34%**), though the difference is not statistically significant at $\alpha = 0.05$ (**Mann-Whitney $U = 210.0$, $p = 0.1325$**), underscoring how differential testing coverage and demographics confound raw state-level CFR comparisons.

---

## Recommendations
1. **Deploy Mobile Second-Dose Outreach in High-CFR, Low-Completion States:** Focus recall campaigns and rural vaccination clinics on **Uttar Pradesh (15.6% 2nd-dose share; 1.33% CFR)**, **Bihar (16.1%; 1.33% CFR)**, **Madhya Pradesh (16.2%; 1.33% CFR)**, and **Punjab (2.72% CFR)** to close the two-dose protection gap.
2. **Enforce Minimum Per-Capita Diagnostic Testing Benchmarks:** Expand RT-PCR and Rapid Antigen testing in high-CFR states where case detection lags testing growth ($\rho = 0.931$), ensuring early clinical triage before severe hypoxia develops.
3. **Diversify Vaccine Cold-Chain Allocation:** Because **CoviShield accounts for 83.8%–89.5%** of doses across the top 10 states (with **Covaxin at 10.5%–16.0%** and **Sputnik V < 0.25%**), maintain dual-vaccine buffer inventories in high-burden states (`>500,000` cases) to mitigate single-supplier bottlenecks.

---

## Quantified Public-Health Impact
* **Closing the Second-Dose Gap in Top 3 Lagging States:** Lifting second-dose completion in **Uttar Pradesh (54.45M doses)**, **Madhya Pradesh (35.46M doses)**, and **Bihar (27.83M doses)** from ~15.9% to the **25.7% benchmark** achieved by Maharashtra would transition approximately **11.5 million additional citizens** to full two-dose protection.
* **Narrowing Excess Fatality in High-CFR States:** Bringing **Punjab (2.72% CFR)** and **Maharashtra (2.11% CFR)** down toward the **1.34% national CFR** through earlier testing and full vaccination would avert roughly **8,280 to 48,900+ deaths** across equivalent cumulative caseloads.

---

## Limitations & Caveats
1. **Observational Ecological Data (Association vs. Causation):** State-level comparisons cannot isolate causal vaccine efficacy because age demographics, hospital ICU density, and comorbidity rates vary across states (reflected in the non-significant cross-sectional Mann-Whitney test, $p = 0.1325$).
2. **Surveillance & Denominator Bias:** States with lower testing intensity under-detect mild infections, inflating observed CFR (`Deaths / Confirmed`) relative to true Infection Fatality Rates.
3. **Reporting Horizon & Audit Corrections:** Data spans cumulative MoHFW/ICMR records through August 2021 and includes retrospective state audit adjustments (negative daily increments were clipped at zero when plotting daily incidence waves).
