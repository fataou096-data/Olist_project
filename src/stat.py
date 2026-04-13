import numpy as np

def filter_outliers(df, col, factor=1.5):
    """
    Supprime les valeurs aberrantes d'une colonne d'un DataFrame
    en utilisant la méthode de l'IQR.
    
    :param df: DataFrame pandas
    :param col: colonne à analyser
    :param factor: multiplicateur de l'IQR (par défaut 1.5)
    :return: DataFrame filtré
    """
    Q1 = np.nanquantile(df[col], 0.25)
    Q3 = np.nanquantile(df[col], 0.75)
    IQR = Q3 - Q1
    
    lower_limit = Q1 - (IQR * factor)
    upper_limit = Q3 + (IQR * factor)
    filtered_df = df[(df[col] >= lower_limit) & (df[col] <= upper_limit)]
    filtered_df_percentage = (1- (len(df)-len(filtered_df))/len(df)) * 100


    return filtered_df, filtered_df_percentage