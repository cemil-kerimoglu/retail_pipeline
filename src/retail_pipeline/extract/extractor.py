from pathlib import Path
import pandas as pd
from typing import Dict

def read_dimensions(raw_dir: Path) -> Dict[str, pd.DataFrame]:
    dims = {}
    dims['products'] = pd.read_csv(raw_dir / 'dimensions' / 'products.csv')
    dims['customers'] = pd.read_csv(raw_dir / 'dimensions' / 'customers.csv')
    dims['stores'] = pd.read_csv(raw_dir / 'dimensions' / 'stores.csv')
    dims['promotions'] = pd.read_csv(raw_dir / 'dimensions' / 'promotions.csv')
    return dims

def read_sales_months(raw_dir: Path) -> pd.DataFrame:
    files = sorted((raw_dir / 'raw' / '2024').rglob('sales_2024_*.csv'))
    frames = [pd.read_csv(f) for f in files]
    return pd.concat(frames, ignore_index=True)

def read_returns(raw_dir: Path) -> pd.DataFrame:
    return pd.read_csv(raw_dir / 'raw' / 'returns_2024_Q1.csv')
