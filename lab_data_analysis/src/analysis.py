import pandas as pd
import matplotlib.pyplot as plt
import os

# --- Завантаження локального датасету ---
df = pd.read_csv("data/netflix_titles.csv")

print("HELLO FROM CORRECT FILE")

# --- Перші 5 рядків ---
print("\nПерші 5 рядків:")
print(df.head())

# --- 1.2 Очистка (залишаємо потрібні колонки) ---
df = df[['show_id', 'type', 'title', 'country', 'release_year', 'rating', 'duration']]

# --- 1.3 Видалення пропущених значень ---
df = df.dropna(subset=['country'])

# --- 1.4 Форматування ---
df['release_year'] = df['release_year'].astype(int)
df['is_movie'] = df['type'].apply(lambda x: True if x == 'Movie' else False)

# --- 2.1 Кількість рядків ---
print("\nКількість записів:", len(df))

# --- 2.2 Числові показники ---
filtered = df[df['release_year'] > 2015]

print("\nЗаписів > 2015:", len(filtered))
print("Середній рік:", filtered['release_year'].mean())

top10 = df.sort_values(by='release_year', ascending=False).head(10)
print("\nTop-10 show_id:")
print(top10['show_id'])

# --- 2.3 Категорії ---
ukraine = df[df['country'] == 'Ukraine']
usa = df[df['country'].str.contains('United States', na=False)]

print("\nUkraine записів:", len(ukraine))

both = df[(df['country'] == 'Ukraine') & (df['country'].str.contains('United States', na=False))]
print("Обидві умови:", len(both))

only_ukraine = len(ukraine[~ukraine.index.isin(usa.index)]) / len(df)
print("Частка тільки Ukraine:", only_ukraine)

neither = df[~df.index.isin(ukraine.index) & ~df.index.isin(usa.index)]
print("Ні одна умова:", len(neither))

# --- 2.4 Діапазони ---
count_2020 = len(df[df['release_year'] == 2020])
range_count = len(df[(df['release_year'] >= 2010) & (df['release_year'] <= 2015)])

print("\n2020:", count_2020)
print("2010-2015:", range_count)
print("Більше 2020 ніж діапазон:", count_2020 > range_count)

# --- 2.5 Комбіновані фільтри ---
significant = df[df['release_year'] > 2018]

top5 = significant.sort_values(by='release_year', ascending=False).head(5)
print("\nTop-5 значущих:")
print(top5)

top10_mean = df.sort_values(by='release_year', ascending=False).head(10)['release_year'].mean()
print("Середнє Top-10:", top10_mean)

# --- 2.6 Порівняння груп ---
usa_df = df[df['country'].str.contains('United States', na=False)]
india_df = df[df['country'].str.contains('India', na=False)]

result = pd.DataFrame({
    'category_name': ['USA', 'India'],
    'total_records': [len(usa_df), len(india_df)],
    'average_value': [usa_df['release_year'].mean(), india_df['release_year'].mean()]
})

print("\nПорівняння груп:")
print(result)

# --- 2.7 Складний фільтр ---
complex_filter = df[
    (df['release_year'] > 2015) &
    (df['country'].str.contains('United States', na=False)) &
    ~(df['type'] == 'TV Show')
]

print("\nСкладний фільтр:", len(complex_filter))

# --- Графік ---
df['release_year'].value_counts().sort_index().plot(kind='line')

plt.title("Кількість фільмів по роках")
plt.xlabel("Рік")
plt.ylabel("Кількість")

# створення папок
os.makedirs("results/plots", exist_ok=True)
os.makedirs("results/tables", exist_ok=True)

# збереження графіка
plt.savefig("results/plots/release_year_plot.png")

plt.show()

# --- Збереження таблиці ---
filtered.to_csv("results/tables/filtered_data.csv", index=False)