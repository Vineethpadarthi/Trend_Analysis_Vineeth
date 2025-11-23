"""Feature engineering: landed cost, cost per unit, category mapping."""
import pandas as pd
import numpy as np

def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # ensure numeric
    for col in ['Total Value (INR)', 'Duty Paid (INR)', 'Quantity', 'Unit Price_INR']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
    df['grand_total_inr'] = df.get('Total Value (INR)', 0) + df.get('Duty Paid (INR)', 0)
    # avoid division by zero
    df['landed_cost_per_unit_inr'] = df['grand_total_inr'] / df['Quantity'].replace({0: pd.NA})
    # basic category mapping by HSN prefix or keywords
    def categorize(row):
        h = str(row.get('HS CODE', '')).strip()
        desc = str(row.get('Goods Description', '')).lower()
        if h.startswith('73') or 'steel' in desc: return ('Steel', 'General Steel')
        if 'glass' in desc or 'borosilicate' in desc: return ('Glass', 'Borosilicate')
        if 'spoon' in desc or 'fork' in desc: return ('Cutlery', 'Spoon/Fork')
        if 'plastic' in desc: return ('Plastic', 'General Plastic')
        return ('Other', 'Unknown')
    cats = df.apply(categorize, axis=1, result_type='expand')
    if isinstance(cats, pd.DataFrame) and cats.shape[1]==2:
        df['category'] = cats[0]
        df['sub_category'] = cats[1]
    else:
        df['category'] = 'Other'
        df['sub_category'] = 'Unknown'
    return df
