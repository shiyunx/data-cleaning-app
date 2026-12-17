import pandas as pd
import numpy as np

def clean_data(df):

    # Clean column names
    df.columns = df.columns.str.strip().str.lower()
    df.columns = df.columns.str.replace(" ", "_")

    # Remove empty rows and columns
    df = df.dropna(how="all")
    df = df.dropna(axis=1, how="all")

    # Clean text
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()
        df[col] = df[col].replace(["", "none", "null", "na"], np.nan)

    # Fill missing numbers
    for col in df.select_dtypes(include="number").columns:
        df[col] = df[col].fillna(0)

    # Remove duplicates
    df = df.drop_duplicates()

    return df