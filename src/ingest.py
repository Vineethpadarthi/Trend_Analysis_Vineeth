import os
import pandas as pd
from src.parse_goods_description import parse_description_series
from src.standardize import standardize_unit_series
from src.features import add_features
from pathlib import Path

INPUT_PATH = Path('data/raw/SampleData.xlsx')
OUTPUT_DIR = Path('data/processed')
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def main():
    if not INPUT_PATH.exists():
        print(f"Input not found at {INPUT_PATH}.\nPlease place your Excel file at this path.")
        return
    df = pd.read_excel(INPUT_PATH, sheet_name=0)
    print('Read', df.shape, 'rows')
    # Parse goods description
    parsed = parse_description_series(df['Goods Description'])
    df = pd.concat([df, parsed], axis=1)
    # Standardize unit
    df['unit_standard'] = standardize_unit_series(df['Unit'])
    # Add features
    df = add_features(df)
    out_path = OUTPUT_DIR / 'processed_shipments.csv'
    df.to_csv(out_path, index=False)
    print('Processed data written to', out_path)

if __name__ == '__main__':
    main()
