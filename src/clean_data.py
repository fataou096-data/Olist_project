import pandas as pd
import datetime as dt
import os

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

def df_to_csv(df,file_name, index = False):

    """
    Cette fonction permet de sauvegarder un DataFrame au format csv
    - file_path : le chemin d'acces complet
    - df : le DataFrame à sauvegarder
    - index : "True" ou "False"
    """
    full_path = "../data/processed/"
    full_path = os.path.join(full_path, file_name)
    df.to_csv(full_path, index= index)
    