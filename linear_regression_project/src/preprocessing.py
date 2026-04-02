import pandas as pd

def select_numeric(df: pd.DataFrame) -> pd.DataFrame:
    return df.select_dtypes(include=['int64', 'float64'])


def fill_missing(df: pd.DataFrame) -> pd.DataFrame:
    return df.fillna(df.median())


def remove_outliers(df: pd.DataFrame) -> pd.DataFrame:
    Q1 = df.quantile(0.25)
    Q3 = df.quantile(0.75)
    IQR = Q3 - Q1

    mask = ~((df < (Q1 - 1.5 * IQR)) | (df > (Q3 + 1.5 * IQR))).any(axis=1)
    return df[mask]


def split_features_target(df: pd.DataFrame, target: str):
    X = df.drop(columns=[target])
    y = df[target]
    return X, y