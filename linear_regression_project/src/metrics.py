import pandas as pd
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_log_error,
    d2_absolute_error_score
)

def evaluate(model, X_train, X_test, y_train, y_test):
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)

    results = pd.DataFrame({
        "dataset": ["train", "test"],
        "R2": [
            model.score(X_train, y_train),
            model.score(X_test, y_test)
        ],
        "MAE": [
            mean_absolute_error(y_train, y_train_pred),
            mean_absolute_error(y_test, y_test_pred)
        ],
        "MSLE": [
            mean_squared_log_error(y_train, y_train_pred),
            mean_squared_log_error(y_test, y_test_pred)
        ],
        "D2": [
            d2_absolute_error_score(y_train, y_train_pred),
            d2_absolute_error_score(y_test, y_test_pred)
        ]
    })

    return results, y_train_pred, y_test_pred