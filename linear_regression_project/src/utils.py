from sklearn.preprocessing import PowerTransformer

def transform_data(X_train, X_test):
    pt = PowerTransformer()

    X_train_t = pt.fit_transform(X_train)
    X_test_t = pt.transform(X_test)

    return X_train_t, X_test_t