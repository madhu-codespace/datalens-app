import pandas as pd
import numpy as np

def get_basic_stats(df):
    """Returns basic metadata about the dataframe."""
    stats = {
        "rows": df.shape[0],
        "cols": df.shape[1],
        "missing_values": df.isnull().sum().sum(),
        "duplicates": df.duplicated().sum()
    }
    return stats

def clean_data(df):
    """Basic automated cleaning using Pandas/NumPy."""
    # Fill numerical missing values with median
    num_cols = df.select_dtypes(include=[np.number]).columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())
    
    # Fill categorical missing values with 'Unknown'
    cat_cols = df.select_dtypes(include=['object']).columns
    df[cat_cols] = df[cat_cols].fillna('Unknown')
    
    return df