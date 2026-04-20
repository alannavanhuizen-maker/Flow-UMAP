import numpy as np
import pandas as pd


def arcsinh_transform(df: pd.DataFrame, cofactor: float = 5.0) -> pd.DataFrame:
    return np.arcsinh(df / cofactor)


def remove_debris(df: pd.DataFrame, fsc_col: str = "FSC-A", ssc_col: str = "SSC-A") -> pd.DataFrame:
    mask = (df[fsc_col] > 0) & (df[ssc_col] > 0)
    return df[mask].reset_index(drop=True)
