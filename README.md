# Metabolic Syndrome Risk Profiling in US Adults (CDC NHANES 2017–2018)

An end-to-end, modular clinical data science pipeline analyzing demographic, socioeconomic, and behavioral determinants of **NCEP ATP III Metabolic Syndrome** across $N = 2,281$ adult participants from the CDC National Health and Nutrition Examination Survey (NHANES 2017–2018).

## Clinical & Analytical Scope
* **Outcome Definition (NCEP ATP III):** Presence of $\ge 3$ of 5 cardiometabolic risk factors:
  1. **Abdominal Obesity:** Waist circumference $\ge 102\text{ cm}$ (men) or $\ge 88\text{ cm}$ (women)
  2. **Elevated Blood Pressure:** Mean systolic BP $\ge 130\text{ mmHg}$, mean diastolic BP $\ge 85\text{ mmHg}$, or antihypertensive medication use
  3. **Impaired Fasting Glucose:** Fasting plasma glucose $\ge 100\text{ mg/dL}$ or glucose-lowering medication/insulin use
  4. **Hypertriglyceridemia:** Fasting serum triglycerides $\ge 150\text{ mg/dL}$
  5. **Reduced HDL-C:** $< 40\text{ mg/dL}$ (men) or $< 50\text{ mg/dL}$ (women)
* **Data Engineering:** Multi-table inner/left joins across 10 NHANES `.XPT` files (`DEMO_J`, `BMX_J`, `BPX_J`, `GLU_J`, `HDL_J`, `TRIGLY_J`, `PAQ_J`, `SLQ_J`, `SMQ_J`, `ALQ_J`), automated sanitization of SAS XPT IBM-float zero artifacts (`5.397605e-79`), and clinically validated feature engineering.
* **Statistical Profiling:** Stratified prevalence and ATP III component burden aggregations, Pearson's $\chi^2$ contingency tests, and non-parametric Mann–Whitney *U* tests.

## Key Findings
* **Cohort Burden:** Overall unweighted MetS prevalence was **37.62%** ($858 / 2,281$ adults; mean ATP III score $2.08 / 5.00$).
* **Sex-Specific Component Divergence:** Composite prevalence was comparable between females (39.13%) and males (36.01%, $p = 0.135$), but component drivers differed markedly: females exhibited higher abdominal obesity (69.39% vs. 46.30%) and low HDL-C (32.74% vs. 24.01%), whereas males showed higher impaired fasting glucose (70.67% vs. 57.97%) and elevated triglycerides (23.92% vs. 15.94%).
* **Primary Correlates:** Age ($p < 0.0001$), BMI ($p < 0.0001$), race/ethnicity ($p < 0.0001$), physical activity guideline adherence ($\ge 150\text{ min/wk}$, $p < 0.0001$), smoking status ($p < 0.0001$), alcohol consumption ($p = 0.00001$), and socioeconomic status (`INDFMPIR`, $p = 0.00189$) all demonstrated statistically significant associations.
* **Methodological Note:** Results represent unweighted fasting subsample estimates; applying NHANES Mobile Examination Center / fasting subsample weights (`WTSAF2YR`) is required for nationally representative population inference.

## Visual Highlights

### NCEP ATP III Component Burden by Sex
![ATP III Components by Sex](reports/figures/01_atp_components_by_sex.png)

### Demographic & Behavioral Risk Gradients
![Risk Gradients Grid](reports/figures/02_risk_gradients_grid.png)

### Continuous Biomarker & Lifestyle Distributions
![Continuous Distributions](reports/figures/03_continuous_distributions.png)

## Data Source
Raw and processed data files are excluded from version control via `.gitignore`. To reproduce the pipeline from scratch, download the following 10 SAS Transport (`.XPT`) files from the **CDC NHANES 2017–2018** survey cycle (`[https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?BeginYear=2017](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?BeginYear=2017)`) and place them inside `data/raw/`:
- **Demographics:** `DEMO_J.XPT`
- **Examination:** `BMX_J.XPT`, `BPX_J.XPT`
- **Laboratory:** `GLU_J.XPT`, `HDL_J.XPT`, `TRIGLY_J.XPT`
- **Questionnaire:** `PAQ_J.XPT`, `SLQ_J.XPT`, `SMQ_J.XPT`, `ALQ_J.XPT`

## Project Structure
```text
├── data/
│   ├── raw/                  # CDC NHANES 2017–2018 .XPT files
│   └── processed/            # nhanes_clean.csv, nhanes_featured.csv
├── notebooks/
│   └── 01_executive_eda.ipynb
├── reports/
│   └── figures/              # Exported high-DPI PNG figures
├── src/
│   ├── __init__.py
│   ├── variables.py          # NHANES file manifests, variable maps, clinical cutoffs
│   ├── ingest_clean.py       # .XPT ingestion, SAS float sanitization, missing recoding
│   ├── calculation.py        # NCEP ATP III flags, risk score, behavioral/SES tiers
│   ├── profiling.py          # Stratified prevalence tables, Chi-square & Mann-Whitney U tests
│   └── plotting.py           # Seaborn/Matplotlib visualizations
├── requirements.txt
└── README.md
```

## Setup & Execution
```bash
# 1. Create and activate a virtual environment
python -m venv myenv
source myenv/bin/activate        # On Windows: myenv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the notebook
# Open notebooks/01_executive_eda.ipynb in VS Code, select the `myenv` kernel, and click "Run All".
# (If running outside VS Code, install `notebook` and run `jupyter notebook notebooks/01_executive_eda.ipynb`.)
```
