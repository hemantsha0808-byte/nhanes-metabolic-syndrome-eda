import numpy as np
import pandas as pd
from src import variables

def add_met_syndrome_features (df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df['flag_waist'] = (
        ((df['RIAGENDR'] == 'Male') & (df['BMXWAIST'] >= variables.WAIST_CUTOFF_MALE)) 
        | ((df['RIAGENDR'] == 'Female') & (df['BMXWAIST'] >= variables.WAIST_CUTOFF_FEMALE))
    ).astype(int)

    df['flag_bp'] = (
        (df['sys_bp_mean'] >= variables.BP_CUTOFF[0]) 
        | (df['dia_bp_mean'] >= variables.BP_CUTOFF[1])
    ).astype(int)

    df['flag_glucose'] = (df['LBXGLU'] >= variables.FGL_CUTOFF).astype(int)
    df['flag_triglyc'] = (df['LBXTR'] >= variables.TRIGLYC_CUTOFF).astype(int)

    df['flag_hdl'] = (
        ((df['RIAGENDR'] == 'Male') & (df['LBDHDD'] < variables.HDL_CUTOFF_MALE)) 
        | ((df['RIAGENDR'] == 'Female') & (df['LBDHDD'] < variables.HDL_CUTOFF_FEMALE))
    ).astype(int)

    flag_cols = ['flag_waist', 'flag_bp', 'flag_glucose', 'flag_triglyc', 'flag_hdl']
    df['met_syndrome_score'] = df[flag_cols].sum(axis=1)
    df['has_met_syndrome'] = (df['met_syndrome_score'] >= 3).astype(int)

    return df

def add_physical_activity_features (df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    activity_mins = pd.Series(0.0, index=df.index)

    for domain, (flag_col, days_col, mins_col) in variables.PHYS_ACTIVITY_COLS.items():
        domain_mins = np.where(
            df[flag_col] == 1,
            (df[days_col] * df[mins_col]).fillna(0),
            0.0,
        )

        weight = 2.0 if 'vigrous' in domain or 'vigorous' in domain else 1.0
        activity_mins += domain_mins * weight

    df['total_weekly_pa_mins'] = activity_mins
    df['meets_pa_guidelines'] = (
        df['total_weekly_pa_mins'] >= variables.PHYS_ACT_CUTOFF
    ).astype(int)

    return df

def add_sleep_features (df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df['avg_sleep_hours'] = (((5 * df['SLD012']) + (2 * df['SLD013']))/7).round(2)

    df['sleep_category'] = pd.cut(
        df['avg_sleep_hours'],
        bins=[0, variables.SHORT_SLEEP_CUTOFF, variables.LONG_SLEEP_CUTOFF + 0.01, np.inf],
        right=False,
        labels=['Short', 'Optimal', 'Long']
    )

    return df

def add_smoking_status (df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    conditions = [
        df['SMQ020'] == 2,
        (df['SMQ020'] == 1) & (df['SMQ040'] == 3),
        (df['SMQ020'] == 1) & (df['SMQ040'].isin([1, 2]))
    ]
    choices = [
        'Never',
        'Former',
        'Current'
    ]
    df['smoking_status'] = np.select(conditions, choices, default=None)
    df['cigarettes_per_day'] = np.where(
        df['smoking_status'].isin(['Never', 'Former']),
        0.0,
        df['SMD650']
    )

    return df

def add_alcohol_category (df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    conditions = [
        (df['ALQ111'] == 2) | ((df['ALQ111'] == 1) & (df['ALQ121'] == 0)),
        (df['ALQ121'] >= 1) & (((df['RIAGENDR'] == 'Male') & (df['ALQ130'] <= 2)) | ((df['RIAGENDR'] == 'Female') & (df['ALQ130'] <= 1))) & ((df['ALQ142'] == 0) | (df['ALQ142'].isna())),
        (df['ALQ121'] >= 1) & ((((df['RIAGENDR'] == 'Male') & (df['ALQ130'] > 2)) | ((df['RIAGENDR'] == 'Female') & (df['ALQ130'] > 1))) | (df['ALQ142'] >= 1))
    ]
    choices = [
        'Non-drinker',
        'Moderate',
        'Heavy'
    ]

    df['alcohol_category'] = np.select(conditions, choices, default=None)

    return df

def engineer_all_features (df: pd.DataFrame) -> pd.DataFrame:
    df = add_met_syndrome_features(df)
    df = add_physical_activity_features(df)
    df = add_sleep_features(df)
    df = add_smoking_status(df)
    df = add_alcohol_category(df)

    df['age_group'] = pd.cut(
        df['RIDAGEYR'],
        bins=[17, 39, 59, np.inf],
        labels=['18-39 (Young Adult)', '40-59 (Middle-Aged)', '60+ (Older Adult)'],
    )
    df['ses_tier'] = pd.cut(
        df['INDFMPIR'],
        bins=[-0.01, 1.30, 3.50, np.inf],
        labels=['Low Income (<1.30)', 'Middle Income (1.30-3.50)', 'High Income (>3.50)']
    )

    return df