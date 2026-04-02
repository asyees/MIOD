import os
import pandas as pd

from src.data_loader import load_data
from src.preprocessing import (
    select_numeric, fill_missing,
    remove_outliers, split_features_target
)
from src.visualization import plot_correlation, plot_scatter
from src.models import train_linear, train_ridge
from src.metrics import evaluate
from src.utils import transform_data

from sklearn.model_selection import train_test_split


# -------------------------
# 1. LOAD DATA
# -------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(BASE_DIR, "data", "data.csv")

print("Loading from:", data_path)

df = load_data(data_path)

print("RAW SHAPE:", df.shape)
print(df.head())
print(df.dtypes)


# -------------------------
# 2. PREPROCESSING
# -------------------------
df = select_numeric(df)
print("AFTER SELECT NUMERIC:", df.shape)

if df.shape[1] == 0:
    raise ValueError("❌ Немає числових колонок!")

df = fill_missing(df)
df = remove_outliers(df)

print("AFTER CLEANING:", df.shape)


# -------------------------
# 2.5 REMOVE ID COLUMN
# -------------------------
if 'Id' in df.columns:
    df = df.drop('Id', axis=1)
    print("Removed 'Id' column, new shape:", df.shape)


# -------------------------
# 3. TARGET
# -------------------------
target = 'quality'
print("TARGET:", target)

if target not in df.columns:
    raise ValueError(f"❌ Колонка '{target}' не знайдена! Доступні колонки: {list(df.columns)}")


# -------------------------
# 4. CORRELATION
# -------------------------
plot_correlation(df)

corr = df.corr()
corr_target = corr[target].sort_values(ascending=False)

print("\nCorrelation with target:")
print(corr_target)


# -------------------------
# 5. FEATURES / TARGET
# -------------------------
X, y = split_features_target(df, target)


# -------------------------
# 6. TRAIN / TEST SPLIT
# -------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Train shape:", X_train.shape)
print("Test shape:", X_test.shape)


# -------------------------
# 7. LINEAR REGRESSION
# -------------------------
lin_model = train_linear(X_train, y_train)

lin_results, y_train_pred, y_test_pred = evaluate(
    lin_model, X_train, X_test, y_train, y_test
)

print("\n=== Linear Regression ===")
print(lin_results)


# -------------------------
# 8. VISUALIZATION
# -------------------------
feature = corr_target.index[1] if len(corr_target) > 1 else corr_target.index[0]

plot_scatter(
    X_train, X_test, y_train, y_test,
    y_train_pred, y_test_pred,
    feature, target
)


# -------------------------
# 9. TRANSFORM + LINEAR
# -------------------------
X_train_t, X_test_t = transform_data(X_train, X_test)

lin_model_t = train_linear(X_train_t, y_train)

lin_t_results, _, _ = evaluate(
    lin_model_t, X_train_t, X_test_t, y_train, y_test
)

print("\n=== Linear + Transform ===")
print(lin_t_results)


# -------------------------
# 10. RIDGE (alpha=1)
# -------------------------
ridge_model = train_ridge(X_train, y_train, alpha=1.0)

ridge_results, _, _ = evaluate(
    ridge_model, X_train, X_test, y_train, y_test
)

print("\n=== Ridge (alpha=1) ===")
print(ridge_results)


# -------------------------
# 10.5 RIDGE + TRANSFORM (alpha=1)
# -------------------------
ridge_t_model = train_ridge(X_train_t, y_train, alpha=1.0)

ridge_t_results, _, _ = evaluate(
    ridge_t_model, X_train_t, X_test_t, y_train, y_test
)

print("\n=== Ridge + Transform (alpha=1) ===")
print(ridge_t_results)


# -------------------------
# 11. RIDGE (alpha=10)
# -------------------------
ridge_model2 = train_ridge(X_train, y_train, alpha=10.0)

ridge2_results, _, _ = evaluate(
    ridge_model2, X_train, X_test, y_train, y_test
)

print("\n=== Ridge (alpha=10) ===")
print(ridge2_results)


# -------------------------
# 12. FINAL COMPARISON
# -------------------------
results_list = []

results_list.append(lin_results.assign(model="Linear"))
results_list.append(lin_t_results.assign(model="Linear+Transform"))
results_list.append(ridge_results.assign(model="Ridge_alpha=1"))
results_list.append(ridge2_results.assign(model="Ridge_alpha=10"))
results_list.append(ridge_t_results.assign(model="Ridge+Transform"))

final = pd.concat(results_list)

print("\n=== FINAL COMPARISON ===")
print(final)


# -------------------------
# 13. SUMMARY (ВИПРАВЛЕНО)
# -------------------------
print("\n" + "="*50)
print("📊 SUMMARY OF BEST MODELS:")
print("="*50)

# Скидаємо індекси та фільтруємо ТІЛЬКИ тестові дані
test_results = final[final['dataset'] == 'test'].reset_index(drop=True)

# Виводимо всі тестові результати для наочності
print("\nTest results:")
print(test_results[['model', 'R2', 'MAE', 'MSLE']].to_string(index=False))

# Знаходимо найкращу модель за R²
best_idx = test_results['R2'].idxmax()
best_model = test_results.loc[best_idx]

print(f"\n🏆 BEST MODEL: {best_model['model']}")
print(f"   R²_test:  {best_model['R2']:.4f}")
print(f"   MAE:      {best_model['MAE']:.4f}")
print(f"   MSLE:     {best_model['MSLE']:.4f}")
print(f"   D²:       {best_model['D2']:.4f}")

# Знаходимо найгіршу модель за R²
worst_idx = test_results['R2'].idxmin()
worst_model = test_results.loc[worst_idx]

print(f"\n📉 WORST MODEL: {worst_model['model']}")
print(f"   R²_test:  {worst_model['R2']:.4f}")
print(f"   MAE:      {worst_model['MAE']:.4f}")

# Порівняння всіх моделей
print("\n" + "="*50)
print("📈 RANKING (best to worst):")
print("="*50)

# Сортуємо за R² (від найкращого до найгіршого)
ranked = test_results.sort_values('R2', ascending=False).reset_index(drop=True)
for i, row in ranked.iterrows():
    print(f"{i+1}. {row['model']:20} R² = {row['R2']:.4f} | MAE = {row['MAE']:.4f}")