from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score


def train_sales_model(df):

    data = df.copy()

    # Convert categorical columns to numeric
    data = data.copy()

    categorical_cols = [
        "Category",
        "Region",
        "Segment",
        "Ship Mode"
    ]

    data = data.join(
        __import__("pandas").get_dummies(
            data[categorical_cols],
            drop_first=True
        )
    )

    features = [
        "Quantity",
        "Discount",
        "Shipping Days",
        "Year",
        "Month"
    ]

    dummy_columns = [
        col for col in data.columns
        if col.startswith("Category_")
        or col.startswith("Region_")
        or col.startswith("Segment_")
        or col.startswith("Ship Mode_")
    ]

    features.extend(dummy_columns)

    X = data[features]
    y = data["Sales"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)

    return model, mae, r2