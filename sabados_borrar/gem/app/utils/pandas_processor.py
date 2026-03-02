import pandas as pd
from datetime import datetime
from typing import List, Dict

def calculate_ages_vectorized(years: List[int]) -> List[Dict]:
    """Usa Pandas para calcular edades de forma eficiente (Atomic Utility)"""
    df = pd.DataFrame(years, columns=['birth_year'])
    current_year = datetime.now().year
    df['age'] = current_year - df['birth_year']
    return df.to_dict(orient='records')
