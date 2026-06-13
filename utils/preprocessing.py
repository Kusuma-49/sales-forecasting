import pandas as pd

def remove_missing_values(df):
    return df.dropna()

def remove_duplicates(df):
    return df.drop_duplicates()

def convert_date(df):
    df["Date"] = pd.to_datetime(df["Date"])
    return df

def dataset_summary(df):
    return {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values": int(df.isnull().sum().sum()),
        "Duplicates": int(df.duplicated().sum())
    }