import pandas as pd

def load_dataset(path: str) -> pd.DataFrame:
    """
    Завантаження датасету
    """
    df = pd.read_csv(path)
    return df


def preview_data(df: pd.DataFrame):
    """
    Вивід перших 5 рядків
    """
    print("Перші 5 рядків:")
    print(df.head())