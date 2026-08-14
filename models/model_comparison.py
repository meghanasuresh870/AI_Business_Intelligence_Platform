from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import pandas as pd


def compare_models(df):

    data = df.copy()

    data = pd.get_dummies(
        data,
        columns=[
            "Category",
            "Region",
            "Segment",
            "Ship Mode"
        ],
        drop_first=True
    )

    features = [
        "Quantity",
        "Discount",
        "Shipping Days",
        "Year",
        "Month"
    ]

    features += [
        col for col in data.columns
        if col.startswith("Category_")
        or col.startswith("Region_")
        or col.startswith("Segment_")
        or col.startswith("Ship Mode_")
    ]

    X = data[features]
    y = data["Sales"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=42),
        "Random Forest": RandomForestRegressor(
            random_state=42,
            n_estimators=200
        )
    }

    results = []

    for name, model in models.items():

        model.fit(X_train, y_train)

        pred = model.predict(X_test)

        results.append({
            "Model": name,
            "MAE": round(mean_absolute_error(y_test, pred), 2),
            "R2 Score": round(r2_score(y_test, pred), 4)
        })

    return pd.DataFrame(results)