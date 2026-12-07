import pandas as pd

def clean_data(df):

    # Clean column names
    df.columns = df.columns.str.strip().str.lower()
    df.columns = df.columns.str.replace(" ", "_")

    # Remove empty rows and columns
    df = df.dropna(how="all")
    df = df.dropna(axis=1, how="all")

    # Remove duplicates
    df = df.drop_duplicates()

    # Clean text
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()
        df[col] = df[col].replace(["", "NULL", "null", "None", "N/A", "NA", "nan"], pd.NA)
        df[col] = df[col].fillna("Unknown")

    # Fill missing numbers
    for col in df.select_dtypes(include="number").columns:
        df[col] = df[col].fillna(0)

    return df
