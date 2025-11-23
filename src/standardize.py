import pandas as pd

UNIT_MAP = {
    'PCS':'PCS', 'PC':'PCS', 'PIECES':'PCS', 'NOS':'PCS', 'NO':'PCS',
    'KGS':'KGS', 'KG':'KGS', 'MT':'MT', 'TON':'MT', 'SET':'SETS', 'SETS':'SETS'
}

def standardize_unit(u):
    if pd.isna(u):
        return None
    s = str(u).strip().upper()
    return UNIT_MAP.get(s, s)

def standardize_unit_series(series: pd.Series) -> pd.Series:
    return series.fillna('').astype(str).str.strip().str.upper().map(UNIT_MAP).fillna(series)
