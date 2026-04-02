import matplotlib.pyplot as plt
import seaborn as sns


def plot_correlation(df):
    corr = df.corr()
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
    plt.title('Кореляційна матриця')
    plt.tight_layout()
    plt.show()
    plt.close()  # ← Додайте це - закриває графік після відображення


def plot_scatter(X_train, X_test, y_train, y_test,
                 y_train_pred, y_test_pred, feature, target):
    plt.figure(figsize=(10, 6))

    # Реальні значення
    plt.scatter(X_train[feature], y_train, label="train (real)", alpha=0.5)
    plt.scatter(X_test[feature], y_test, label="test (real)", alpha=0.5)

    # Передбачені значення
    plt.scatter(X_train[feature], y_train_pred, label="train (pred)", marker='x', alpha=0.7)
    plt.scatter(X_test[feature], y_test_pred, label="test (pred)", marker='x', alpha=0.7)

    plt.xlabel(feature)
    plt.ylabel(target)
    plt.title(f'Залежність {target} від {feature}')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    plt.close()  # ← Додайте це