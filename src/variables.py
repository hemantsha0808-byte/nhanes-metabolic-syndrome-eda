NHANES_SCHEMA = {
    "DEMO_J.xpt":   ["SEQN", "RIDAGEYR", "RIAGENDR", "RIDRETH3", "INDFMPIR"],
    "BMX_J.xpt":    ["SEQN", "BMXWAIST", "BMXBMI"],
    "BPX_J.xpt":    ["SEQN", "BPXSY1", "BPXSY2", "BPXSY3", "BPXDI1", "BPXDI2", "BPXDI3"],
    "GLU_J.xpt":    ["SEQN", "LBXGLU"],
    "TRIGLY_J.xpt": ["SEQN", "LBXTR"],
    "HDL_J.xpt":    ["SEQN", "LBDHDD"],
    "PAQ_J.xpt":    ['SEQN', 'PAQ605', 'PAQ610', 'PAD615', 'PAQ620', 'PAQ625', 'PAD630', 'PAQ635', 'PAQ640', 'PAD645', 'PAQ650', 'PAQ655', 'PAD660', 'PAQ665', 'PAQ670', 'PAD675', 'PAD680'],
    "SLQ_J.xpt":    ['SEQN', 'SLD012', 'SLD013', 'SLQ050'],
    "SMQ_J.xpt":    ['SEQN', 'SMQ020', 'SMQ040', 'SMD650'],
    "ALQ_J.xpt":    ['SEQN', 'ALQ111', 'ALQ121', 'ALQ130', 'ALQ142']
}

# Cut-off Parameters for Demographics and Socioeconomics
MIN_ADULT_CUTOFF = 18
AGE_RISK_CUTOFF = 45
GENDER_MAP = {
    1.0: 'Male',
    2.0: 'Female'
}
INDFMPIR_CUTOFF = 1.3
RACE_ETHNICITY_MAP = {
    1.0: 'Mexican American',
    2.0: 'Other Hispanic',
    3.0: 'Non-Hispanic White',
    4.0: 'Non-Hispanic Black',
    6.0: 'Non-Hispanic Asian',
    7.0: 'Other Race',
}

# Cut-off Parameters for Body and Vitals
WAIST_CUTOFF_MALE = 102
WAIST_CUTOFF_FEMALE = 88
BP_CUTOFF = (130, 85)

# Cut-off Parameters for Lab Panels
FGL_CUTOFF = 100
HBA1C_CUTOFF = 5.7
TRIGLYC_CUTOFF = 150
HDL_CUTOFF_MALE = 40
HDL_CUTOFF_FEMALE = 50

# Cut-off Parameters for Lifestyle and Conditions
SHORT_SLEEP_CUTOFF = 7
LONG_SLEEP_CUTOFF = 9
PHYS_ACT_CUTOFF = 150


ONE_DIGIT_COLS   = ["RIAGENDR", "PAQ605", "PAQ620", "PAQ635", "PAQ650", "PAQ665", "SLQ050", "SMQ020", "SMQ040", "ALQ111"]
TWO_DIGIT_COLS   = ["PAQ610", "PAQ625", "PAQ640", "PAQ655", "PAQ670", "SLD012", "SLD013", "ALQ121", "ALQ142"]
THREE_DIGIT_COLS = ["SMD650", "ALQ130"]
FOUR_DIGIT_COLS  = ["PAD615", "PAD630", "PAD645", "PAD660", "PAD675", "PAD680"]
SENTINEL_MAP = {
    **{col: [7, 9] for col in ONE_DIGIT_COLS},
    **{col: [77, 99] for col in TWO_DIGIT_COLS},
    **{col: [777, 999] for col in THREE_DIGIT_COLS},
    **{col: [7777, 9999] for col in FOUR_DIGIT_COLS},
}

ATP_III_CORE_COLS = [
    "BMXWAIST",
    "LBXTR",
    "LBDHDD",
    "LBXGLU",
    "sys_bp_mean",
    "dia_bp_mean",
]

PHYS_ACTIVITY_COLS = {
    'vigrous_work'   : ['PAQ605', 'PAQ610', 'PAD615'],
    'moderate_work'  : ['PAQ620', 'PAQ625', 'PAD630'],
    'active_transp'  : ['PAQ635', 'PAQ640', 'PAD645'],
    'vigrous_recre'  : ['PAQ650', 'PAQ655', 'PAD660'],
    'moderate_recre' : ['PAQ665', 'PAQ670', 'PAD675']
}