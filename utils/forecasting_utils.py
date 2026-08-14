import pandas as pd
import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error


# =========================================================
# NORMALIZE COLUMN NAME
# =========================================================

def _normalize_column_name(column):

    column = (
        str(column)
        .strip()
        .lower()
        .replace("_", " ")
        .replace("-", " ")
    )

    return " ".join(column.split())


# =========================================================
# FIND COLUMN
# =========================================================

def _find_column(df, possible_names):

    normalized_columns = {
        _normalize_column_name(column): column
        for column in df.columns
    }

    for name in possible_names:

        normalized_name = _normalize_column_name(name)

        if normalized_name in normalized_columns:
            return normalized_columns[normalized_name]

    return None


# =========================================================
# PREPARE FORECASTING DATA
# =========================================================

def prepare_forecasting_data(
    df,
    date_column,
    value_column
):

    if df is None or df.empty:
        raise ValueError(
            "Dataset is empty."
        )

    if not date_column:
        raise ValueError(
            "Date column is required."
        )

    if not value_column:
        raise ValueError(
            "Metric column is required."
        )

    if date_column not in df.columns:
        raise ValueError(
            f"Date column '{date_column}' not found."
        )

    if value_column not in df.columns:
        raise ValueError(
            f"Metric column '{value_column}' not found."
        )

    data = df[
        [
            date_column,
            value_column
        ]
    ].copy()

    data[date_column] = pd.to_datetime(
        data[date_column],
        errors="coerce"
    )

    data[value_column] = pd.to_numeric(
        data[value_column],
        errors="coerce"
    )

    data = data.dropna(
        subset=[
            date_column,
            value_column
        ]
    )

    if data.empty:
        raise ValueError(
            "No valid date and numeric values "
            "available for forecasting."
        )

    monthly_data = (
        data
        .groupby(
            data[date_column].dt.to_period("M")
        )[value_column]
        .sum()
        .reset_index()
    )

    monthly_data[date_column] = (
        monthly_data[date_column]
        .dt.to_timestamp()
    )

    monthly_data = monthly_data.sort_values(
        date_column
    ).reset_index(drop=True)

    return monthly_data


# =========================================================
# FORECAST SALES / BUSINESS METRIC
# =========================================================

def forecast_sales(
    df,
    periods=6,
    date_column=None,
    sales_column=None,
    metric_column=None
):

    # -----------------------------------------------------
    # Support both sales_column and metric_column
    # -----------------------------------------------------

    if metric_column is None:
        metric_column = sales_column

    if not date_column:
        raise ValueError(
            "Date column is required."
        )

    if not metric_column:
        raise ValueError(
            "Metric column is required."
        )

    # -----------------------------------------------------
    # Prepare monthly data
    # -----------------------------------------------------

    monthly_data = prepare_forecasting_data(
        df,
        date_column,
        metric_column
    )

    if len(monthly_data) < 3:
        raise ValueError(
            "At least 3 months of data are required "
            "for forecasting."
        )

    # -----------------------------------------------------
    # Create time feature
    # -----------------------------------------------------

    monthly_data["Time"] = np.arange(
        len(monthly_data)
    )

    X = monthly_data[
        ["Time"]
    ]

    y = monthly_data[
        metric_column
    ]

    # -----------------------------------------------------
    # Train Linear Regression
    # -----------------------------------------------------

    model = LinearRegression()

    model.fit(
        X,
        y
    )

    # -----------------------------------------------------
    # Future periods
    # -----------------------------------------------------

    future_time = np.arange(
        len(monthly_data),
        len(monthly_data) + periods
    )

    # -----------------------------------------------------
    # Future dates
    # -----------------------------------------------------

    last_date = monthly_data[
        date_column
    ].max()

    future_dates = pd.date_range(
        start=(
            last_date
            + pd.offsets.MonthBegin(1)
        ),
        periods=periods,
        freq="MS"
    )

    # -----------------------------------------------------
    # Generate predictions
    # -----------------------------------------------------

    predictions = model.predict(
        future_time.reshape(-1, 1)
    )

    # -----------------------------------------------------
    # Prevent unrealistic negative forecast
    # -----------------------------------------------------

    predictions = np.maximum(
        predictions,
        0
    )

    # -----------------------------------------------------
    # Forecast dataframe
    # -----------------------------------------------------

    forecast = pd.DataFrame({

        date_column: future_dates,

        f"Forecast {metric_column}":
            predictions

    })

    return monthly_data, forecast


# =========================================================
# FORECAST MODEL EVALUATION
# =========================================================

def evaluate_forecast(
    df,
    date_column,
    metric_column
):

    monthly_data = prepare_forecasting_data(
        df,
        date_column,
        metric_column
    )

    if len(monthly_data) < 4:
        raise ValueError(
            "At least 4 months of data are required "
            "for model evaluation."
        )

    monthly_data["Time"] = np.arange(
        len(monthly_data)
    )

    X = monthly_data[
        ["Time"]
    ]

    y = monthly_data[
        metric_column
    ]

    split = max(
        1,
        int(len(monthly_data) * 0.8)
    )

    if split >= len(monthly_data):
        split = len(monthly_data) - 1

    X_train = X.iloc[:split]
    X_test = X.iloc[split:]

    y_train = y.iloc[:split]
    y_test = y.iloc[split:]

    model = LinearRegression()

    model.fit(
        X_train,
        y_train
    )

    predictions = model.predict(
        X_test
    )

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    rmse = np.sqrt(
        mean_squared_error(
            y_test,
            predictions
        )
    )

    non_zero = y_test != 0

    if non_zero.any():

        mape = (
            np.mean(
                np.abs(
                    (
                        y_test[non_zero]
                        - predictions[non_zero]
                    )
                    / y_test[non_zero]
                )
            )
            * 100
        )

    else:

        mape = np.nan

    return {
        "Model": "Linear Regression",
        "MAE": mae,
        "RMSE": rmse,
        "MAPE": mape
    }