from src.load_data import load_dataset, preview_data
from src.preprocess import preprocess_data
from src.visualization import *

def main():
    # 1. Завантаження
    df = load_dataset("data/netflix_titles.csv")
    preview_data(df)

    # 2. Обробка
    df = preprocess_data(df)

    # 3. Візуалізація
    plot_distribution(df)
    plot_bar(df)
    plot_box(df)
    plot_pie(df)
    plot_scatter(df)
    plot_line(df)
    plot_heatmap(df)
    plot_dashboard(df)


if __name__ == "__main__":
    main()