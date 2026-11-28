import pandas as pd
from scipy.stats import chi2_contingency
from scipy.stats import mannwhitneyu

def summarize_prevalence_by_group (df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    df = df.copy()
    summarized_data = (
        df.groupby(group_col, observed=False)
        .agg(
            n                 = ('has_met_syndrome', 'count'),
            mets_cases        = ('has_met_syndrome', 'sum'),
            prevalence_pct    = ('has_met_syndrome', lambda s: round(s.mean()*100, 2)),
            mean_atp_score    = ('met_syndrome_score', lambda s: round(s.mean(), 2)),
            flag_waist_prev   = ('flag_waist', lambda s: round(s.mean()*100, 2)),
            flag_bp_prev      = ('flag_bp', lambda s: round(s.mean()*100, 2)),
            flag_glucose_prev = ('flag_glucose', lambda s: round(s.mean()*100, 2)),
            flag_triglyc_prev = ('flag_triglyc', lambda s: round(s.mean()*100, 2)),
            flag_hdl_prev     = ('flag_hdl', lambda s: round(s.mean()*100, 2))
        )
        .reset_index()
    )
    return summarized_data

def run_categorical_hypothesis_tests (df: pd.DataFrame, cat_cols: list[str]) -> pd.DataFrame:
    results = []

    for col in cat_cols:
        contingency = pd.crosstab(df[col], df['has_met_syndrome'])
        chi2_stat, p_val, dof, expected = chi2_contingency(contingency)

        results.append({
            'predictor': col,
            'n_valid': int(contingency.values.sum()),
            'chi2_stat' : round(chi2_stat, 3),
            'dof': dof,
            'p_value': round(p_val, 5),
            'significant_05': p_val < 0.05
        })
    
    return pd.DataFrame(results).sort_values('p_value').reset_index(drop=True)

def compare_continuous_predictors (df: pd.DataFrame, num_cols: list[str]) -> pd.DataFrame:
    results = []

    for col in num_cols:
        mets = df.loc[df['has_met_syndrome'] == 1, col].dropna()
        non_mets = df.loc[df['has_met_syndrome'] == 0, col].dropna()

        u_stat, p_val = mannwhitneyu(mets, non_mets, alternative='two-sided')

        results.append({
            'predictor': col,
            'n_mets': len(mets),
            'mets_median': round(mets.median(), 2),
            'mets_iqr': round(mets.quantile(0.75) - mets.quantile(0.25), 2),
            'n_non_mets': len(non_mets),
            'non_mets_median': round(non_mets.median(), 2),
            'non_mets_iqr': round(non_mets.quantile(0.75) - non_mets.quantile(0.25), 2),
            'u_stat': round(u_stat, 1),
            'p_value': round(p_val, 5),
            'significant_05': p_val < 0.05
        })

    return pd.DataFrame(results).sort_values('p_value').reset_index(drop=True)