from pathlib import Path
import numpy as np
import pandas as pd
from src import variables

def load_and_merge_tables(raw_dir: Path) -> pd.DataFrame:
    dfs =[
        pd.read_sas(raw_dir/fname, format='xport', encoding='infer')[cols].set_index('SEQN')
        for fname, cols in variables.NHANES_SCHEMA.items()
    ]
    merged_df = pd.concat(dfs, axis=1, join='outer').reset_index()
    main_database = merged_df[merged_df['RIDAGEYR'] >= variables.MIN_ADULT_CUTOFF]
    return main_database

def clean_and_recode(df: pd.DataFrame) -> pd.DataFrame:
    df = df.replace(variables.SENTINEL_MAP, np.nan)
    df['RIAGENDR'] = df['RIAGENDR'].map(variables.GENDER_MAP)
    df['RIDRETH3'] = df['RIDRETH3'].map(variables.RACE_ETHNICITY_MAP)

    df['sys_bp_mean'] = df[['BPXSY1', 'BPXSY2', 'BPXSY3']].mean(axis=1).round(2)
    df['dia_bp_mean'] = df[['BPXDI1', 'BPXDI2', 'BPXDI3']].mean(axis=1).round(2)

    df = df.dropna(subset=variables.ATP_III_CORE_COLS).copy()

    for col in ['INDFMPIR', 'SLD012', 'SLD013']:
        df[col] = df[col].fillna(df[col].median())
    
    return df

def ingest_clean_nhanes(raw_dir: Path, output_path: Path) -> pd.DataFrame:
    raw_dir = Path(raw_dir)
    output_path = Path(output_path)

    raw_database = load_and_merge_tables(raw_dir=raw_dir)
    num_cols = raw_database.select_dtypes(include='number').columns
    raw_database[num_cols] = raw_database[num_cols].mask(raw_database[num_cols].abs() < 1e-10, 0.0)
    final_database = clean_and_recode(df=raw_database)

    assert final_database['SEQN'].is_unique, "Files contain duplicate SEQN."
    output_path.parent.mkdir(parents=True, exist_ok=True)
    final_database.to_csv(output_path, index=False)

    return final_database