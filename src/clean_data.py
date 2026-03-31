import pandas as pd
import datetime as dt

def col_to_dt(df, col_list, fmt=None, errors="coerce"):
    """
    Convertit les colonnes spécifiées d'un DataFrame en datetime.
    - fmt : format attendu (ex: "%Y-%m-%d")
    - errors : "raise", "coerce", ou "ignore"
    """
    df[col_list] = df[col_list].apply(
        lambda col: pd.to_datetime(col, format=fmt, errors=errors)
    )
    return df
