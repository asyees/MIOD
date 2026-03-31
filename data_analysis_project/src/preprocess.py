import pandas as pd

def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Обробка пропущених значень
    """
    df = df.dropna(subset=['country', 'rating'])
    df['director'] = df['director'].fillna('Unknown')
    return df


def convert_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    Перетворення типів даних
    """
    df['release_year'] = df['release_year'].astype(int)
    return df


def process_duration(df: pd.DataFrame) -> pd.DataFrame:
    """
    Перетворення duration у числовий формат
    """
    df['duration_num'] = df['duration'].str.extract('(\d+)').astype(float)
    return df


def remove_outliers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Видалення аномалій
    """
    df = df[df['duration_num'] < 300]
    return df


def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Повний pipeline обробки
    """
    df = handle_missing_values(df)
    df = convert_types(df)
    df = process_duration(df)
    df = remove_outliers(df)
    return df