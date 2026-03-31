import matplotlib.pyplot as plt
import seaborn as sns
import os

# створюємо папку для графіків
os.makedirs("plots", exist_ok=True)


def plot_distribution(df):
    plt.figure()
    df['duration_num'].plot.hist(bins=30)
    plt.title("Розподіл тривалості")
    plt.xlabel("Хвилини")
    plt.ylabel("Кількість")

    plt.savefig("plots/distribution.png", dpi=300)
    plt.show()


def plot_density(df):
    plt.figure()
    df['duration_num'].plot.kde()
    plt.title("Щільність розподілу")

    plt.savefig("plots/density.png", dpi=300)
    plt.show()


def plot_bar(df):
    plt.figure()
    avg_duration = df.groupby(['type', 'rating'])['duration_num'].mean().unstack()

    avg_duration.plot(kind='bar')
    plt.title("Середня тривалість за типом і рейтингом")
    plt.xlabel("Тип")
    plt.ylabel("Тривалість")
    plt.legend(title="Rating")

    plt.savefig("plots/bar.png", dpi=300)
    plt.show()


def plot_box(df):
    plt.figure()
    sns.boxplot(x='type', y='duration_num', data=df)
    plt.title("Boxplot тривалості")
    plt.xlabel("Тип")
    plt.ylabel("Тривалість")

    plt.savefig("plots/boxplot.png", dpi=300)
    plt.show()


def plot_pie(df):
    plt.figure()
    country_sum = df['country'].value_counts().head(5)

    country_sum.plot.pie(autopct='%1.1f%%')
    plt.title("Топ-5 країн")
    plt.ylabel("")

    plt.savefig("plots/pie.png", dpi=300)
    plt.show()


def plot_scatter(df):
    plt.figure()
    sns.scatterplot(
        x='release_year',
        y='duration_num',
        hue='type',
        data=df
    )
    plt.title("Рік vs Тривалість")
    plt.xlabel("Рік")
    plt.ylabel("Тривалість")

    plt.savefig("plots/scatter.png", dpi=300)
    plt.show()


def plot_line(df):
    plt.figure()
    yearly = df.groupby('release_year')['duration_num'].mean()

    yearly.plot()
    plt.title("Динаміка тривалості")
    plt.xlabel("Рік")
    plt.ylabel("Середня тривалість")

    plt.savefig("plots/line.png", dpi=300)
    plt.show()


def plot_heatmap(df):
    plt.figure()
    corr = df[['release_year', 'duration_num']].corr()

    sns.heatmap(corr, annot=True, cmap='coolwarm')
    plt.title("Кореляційна матриця")

    plt.savefig("plots/heatmap.png", dpi=300)
    plt.show()


def plot_dashboard(df):
    fig, axs = plt.subplots(2, 2, figsize=(12, 8))

    df['duration_num'].plot.hist(ax=axs[0, 0])
    axs[0, 0].set_title("Histogram")

    df.groupby('type')['duration_num'].mean().plot.bar(ax=axs[0, 1])
    axs[0, 1].set_title("Bar")

    sns.boxplot(x='type', y='duration_num', data=df, ax=axs[1, 0])
    axs[1, 0].set_title("Box")

    df.groupby('release_year')['duration_num'].mean().plot(ax=axs[1, 1])
    axs[1, 1].set_title("Line")

    plt.tight_layout()
    plt.savefig("plots/dashboard.png", dpi=300)
    plt.show()