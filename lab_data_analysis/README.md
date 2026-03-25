ЗВІТ З ЛАБОРАТОРНОЇ РОБОТИ №1 МІОД
Аналіз набору даних Netflix

Студентка: Боровик Анастасія
Група: пі41


Мета роботи
Ознайомитися з бібліотекою pandas, навчитися виконувати завантаження, очищення, обробку та аналіз даних, а також їх візуалізацію за допомогою бібліотеки matplotlib.
1. Підготовка набору даних

1.1 Завантаження даних
Для аналізу було використано набір даних Netflix. Дані завантажено за допомогою бібліотеки pandas:
df = pd.read_csv("data/netflix_titles.csv")
Для перевірки коректності завантаження було виведено перші 5 рядків:
print(df.head())

1.2 Очищення даних
Було залишено лише необхідні для аналізу стовпці:
df = df[['show_id', 'type', 'title', 'country', 'release_year', 'rating', 'duration']]

1.3 Обробка пропущених значень
Було видалено всі записи, у яких відсутнє значення у стовпці country:
df = df.dropna(subset=['country'])

1.4 Форматування даних
Було змінено тип даних та створено новий стовпець:
df['release_year'] = df['release_year'].astype(int)
df['is_movie'] = df['type'].apply(lambda x: True if x == 'Movie' else False)

2. Дослідження набору даних
2.1 Кількість записів
Після очищення отримано:
1500 записів

2.2 Робота з числовими показниками
Було відфільтровано записи:
filtered = df[df['release_year'] > 2015]
Результати:
Кількість записів: 546
Середній рік: 2019.45
Отримано топ-10 записів за роком:
top10 = df.sort_values(by='release_year', ascending=False).head(10)

2.3 Дослідження категорій
ukraine = df[df['country'] == 'Ukraine']
usa = df[df['country'].str.contains('United States', na=False)]
Результати:
Ukraine: 290 записів
Обидві умови: 0
Частка тільки Ukraine: 0.193
Жодна умова: 912

2.4 Діапазони значень
count_2020 = len(df[df['release_year'] == 2020])
range_count = len(df[(df['release_year'] >= 2010) & (df['release_year'] <= 2015)])
Результати:
2020: 78
2010–2015: 350
Порівняння: False

2.5 Комбіновані фільтри
significant = df[df['release_year'] > 2018]
Було отримано топ-5 найновіших записів.
Середнє значення для топ-10:
2023.0

2.6 Порівняння груп
usa_df = df[df['country'].str.contains('United States', na=False)]
india_df = df[df['country'].str.contains('India', na=False)]
Результати:
Країна	Кількість	Середній рік
USA	298	2011.62
India	287	2012.69

2.7 Складний фільтр
complex_filter = df[
    (df['release_year'] > 2015) &
    (df['country'].str.contains('United States', na=False)) &
    ~(df['type'] == 'TV Show')
]
 Результат: 53 записи
запуск python src/analysis.py

3. Результати виконання програми
Перші 5 рядків:
  show_id     type    title        country  release_year rating duration
0      s0    Movie  Title 0  United States          2016      G   72 min
1      s1  TV Show  Title 1  United States          2005     PG   73 min
2      s2  TV Show  Title 2         Canada          2003      R  143 min
3      s3    Movie  Title 3             UK          2020     PG   84 min
4      s4  TV Show  Title 4         Canada          2002      R  160 min

Кількість записів: 1500

Записів > 2015: 546
Середній рік: 2019.4450549450548

Top-10 show_id:
1433    s1433
1429    s1429
1157    s1157
187      s187
887      s887
760      s760
589      s589
901      s901
908      s908
909      s909
Name: show_id, dtype: str

Ukraine записів: 290
Обидві умови: 0
Частка тільки Ukraine: 0.19333333333333333
Ні одна умова: 912

2020: 78
2010-2015: 350
Більше 2020 ніж діапазон: False

Top-5 значущих:
     show_id        type       title        country  release_year rating duration  is_movie
1433   s1433   TV Show     Title 1433          India          2023     PG  110 min     False
523     s523    TV Show     Title 523  United States          2023      G  104 min     False
284     s284    Movie      Title 284          India          2023     PG  138 min      True
909     s909    TV Show    Title 909         Canada          2023     PG  138 min     False
276     s276    Movie      Title 276             UK          2023     PG   82 min      True
Середнє Top-10: 2023.0

Порівняння груп:
  category_name  total_records  average_value
0           USA            298    2011.624161
1         India            287    2012.689895

Складний фільтр: 53






4. Висновок
У ході лабораторної роботи було виконано повний цикл аналізу даних: завантаження, очищення, обробка та дослідження набору даних.
Було застосовано різні методи аналізу, включаючи фільтрацію, роботу з категоріальними та числовими змінними, а також побудову графіка.
Отримані результати дозволили дослідити розподіл даних за роками та країнами, що дає змогу зробити висновки про структуру та тенденції у наборі даних.





