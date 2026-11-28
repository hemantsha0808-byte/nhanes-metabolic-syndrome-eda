from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

def configure_plot_style() -> None:
    sns.set_theme(style='whitegrid', context='notebook', palette='deep')
    plt.rcParams['figure.dpi'] = 120
    plt.rcParams['axes.titlesize'] = 12
    plt.rcParams['axes.titleweight'] = 'bold'

def save_if_requested(fig: plt.Figure, save_path: Path | None) -> None:
    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(save_path, dpi=300, bbox_inches='tight')

def plot_atp_components_by_sex (sex_summary: pd.DataFrame, save_path: Path | None = None) -> None:
    flag_labels = {
        'flag_waist_prev': 'Abdominal Obesity\n(Waist)',
        'flag_bp_prev': 'Elevated BP\n(>=130/85)',
        'flag_glucose_prev': 'Impaired Fasting\nGlucose (>=100)',
        'flag_triglyc_prev': 'High Triglycerides\n(>=150)',
        'flag_hdl_prev': 'Low HDL-C\n(<40 M / <50 F)'
    }

    melted_flags = sex_summary.melt(
        id_vars='RIAGENDR',
        value_vars=list(flag_labels.keys()),
        var_name='Component',
        value_name='Prevalence (%)'
    )
    melted_flags['Component'] = melted_flags['Component'].map(flag_labels)

    fig, ax = plt.subplots(figsize=(9, 4.8))
    sns.barplot(data=melted_flags, x='Component', y='Prevalence (%)', hue='RIAGENDR', ax=ax)
    ax.set_title('Prevalence of Individual NCEP ATP III Criteria by Sex')
    ax.set_xlabel('')
    ax.set_ylabel('Prevalence (%)')
    ax.set_ylim(0, 80)
    ax.legend(title='Sex')

    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f%%', padding=3, fontsize=8.5)

    plt.tight_layout()
    save_if_requested(fig, save_path)
    plt.show()

def plot_risk_gradients_grid (
        prevalence_tables: dict[str, pd.DataFrame],
        panel_specs: list[tuple[str, str, str]],
        save_path: Path | None = None
) -> None:
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 8), sharey=True)

    for ax, (col, title, color) in zip(axes.flat, panel_specs):
        tbl = prevalence_tables[col]
        sns.barplot(data=tbl, x=col, y='prevalence_pct', color=color, ax=ax)
        ax.set_title(f'MetS Prevalence by {title}')
        ax.set_xlabel('')
        ax.set_ylabel('MetS Prevalence (%)')
        ax.set_ylim(0, 70)
        ax.tick_params(axis='x', rotation=12)

        for idx, row in tbl.iterrows():
            ax.text(
                idx,
                row['prevalence_pct'] + 1.5,
                f"{row['prevalence_pct']:.1f}%\n(n={int(row['n'])})",
                ha='center',
                va='bottom',
                fontsize=8.5
            )

    plt.tight_layout()
    save_if_requested(fig, save_path)
    plt.show()

def plot_continuous_distributions (
        df: pd.DataFrame,
        cont_specs: list[tuple[str, str]],
        save_path: Path | None = None
) -> None :
    df = df.copy()
    df['MetS Status'] = df['has_met_syndrome'].map({0: 'No MetS (<3 flags)', 1: 'MetS (>=3 flags)'})

    fig, axes = plt.subplots(1, 3, figsize=(13, 4.5))

    for ax, (col, ylabel) in zip(axes, cont_specs):
        sns.boxplot(
            data=df,
            x='MetS Status',
            y=col,
            hue='MetS Status',
            palette={'No MetS (<3 flags)': '#6baed6', 'MetS (>=3 flags)': '#de2d26'},
            legend=False,
            width=0.45,
            ax=ax
        )
        ax.set_title(ylabel)
        ax.set_xlabel('')
        ax.set_ylabel(ylabel)

    plt.tight_layout()
    save_if_requested(fig, save_path)
    plt.show()