import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

DB_PATH = Path('data/processed/shipments.db')

def load_to_sql(csv_path, table_name='shipments', db_path=DB_PATH):
    engine = create_engine(f'sqlite:///{db_path}')
    df = pd.read_csv(csv_path)
    df.to_sql(table_name, engine, if_exists='replace', index=False)
    print('Loaded', len(df), 'rows to', db_path, 'table', table_name)
    return engine

if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print('Usage: python db_load.py data/processed/processed_shipments.csv')
    else:
        load_to_sql(sys.argv[1])
