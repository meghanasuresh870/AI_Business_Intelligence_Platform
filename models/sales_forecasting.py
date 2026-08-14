import pandas as pd
import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error
)


# =========================================================
# VALIDATE INPUT
# =========================================================

def _validate_forecast_input(
    df,
    date_column,
    metric_column
):

    if df is None or df.empty:

        raise ValueError(
            "Dataset is empty."
        )

    if not date_column:

        raise ValueError(
            "Date column is required."
        )

    if not metric_column:

        raise ValueError(
            "Numeric metric column is required."
        )

    if date_column not in df.columns:

        raise ValueError(
            f"Date column '{date_column}' not found."
        )

    if metric_column not in df.columns:

        raise ValueError(
            f"Metric column '{metric_column}' not found."
        )


# =========================================================
# PREPARE MONTHLY BUSINESS DATA
# =========================================================

def prepare_monthly_sales(
    df,
    date_column,
    metric_column
):

    _validate_forecast_input(
        df,
        date_column,
        metric_column
    )

    data = df[
        [
            date_column,
            metric_column
        ]
    ].copy()

    # -----------------------------------------------------
    # Convert date
    # -----------------------------------------------------

    data[date_column] = pd.to_datetime(
        data[date_column],
        errors="coerce"
    )

    # -----------------------------------------------------
    # Convert metric
    # -----------------------------------------------------

    data[metric_column] = pd.to_numeric(
        data[metric_column],
        errors="coerce"
    )

    # -----------------------------------------------------
    # Remove invalid values
    # -----------------------------------------------------

    data = data.dropna(
        subset=[
            date_column,
            metric_column
        ]
    )

    if data.empty:

        raise ValueError(
            "No valid date and numeric values "
            "available for forecasting."
        )

    # -----------------------------------------------------
    # Monthly aggregation
    # -----------------------------------------------------

    monthly_data = (
        data
        .groupby(
            data[date_column].dt.to_period("M")
        )[metric_column]
        .sum()
        .reset_index()
    )

    # -----------------------------------------------------
    # Convert Period → Timestamp
    # -----------------------------------------------------

    monthly_data[date_column] = (
        monthly_data[date_column]
        .dt.to_timestamp()
    )

    # -----------------------------------------------------
    # Sort chronologically
    # -----------------------------------------------------

    monthly_data = (
        monthly_data
        .sort_values(date_column)
        .reset_index(drop=True)
    )

    return monthly_data


# =========================================================
# CALCULATE MAPE
# =========================================================

def _calculate_mape(
    actual,
    predicted
):

    actual = np.asarray(actual)
    predicted = np.asarray(predicted)

    non_zero = actual != 0

    if not non_zero.any():

        return np.nan

    return (
        np.mean(
            np.abs(
                (
                    actual[non_zero]
                    - predicted[non_zero]
                )
                / actual[non_zero]
            )
        )
        * 100
    )


# =========================================================
# EVALUATE FORECASTING MODELS
# =========================================================

def evaluate_forecasting_models(
    df,
    date_column,
    metric_column
):

    monthly_data = prepare_monthly_sales(
        df,
        date_column,
        metric_column
    )

    # -----------------------------------------------------
    # Minimum data requirement
    # -----------------------------------------------------

    if len(monthly_data) < 4:

        raise ValueError(
            "At least 4 months of data are required "
            "to compare forecasting models."
        )

    # -----------------------------------------------------
    # Time feature
    # -----------------------------------------------------

    monthly_data = monthly_data.copy()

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
    # Train / test split
    # -----------------------------------------------------

    split = max(
        2,
        int(len(monthly_data) * 0.8)
    )

    if split >= len(monthly_data):

        split = len(monthly_data) - 1

    X_train = X.iloc[:split]
    X_test = X.iloc[split:]

    y_train = y.iloc[:split]
    y_test = y.iloc[split:]

    results = []

    # =====================================================
    # LINEAR REGRESSION
    # =====================================================

    linear_model = LinearRegression()

    linear_model.fit(
        X_train,
        y_train
    )

    linear_pred = linear_model.predict(
        X_test
    )

    linear_mae = mean_absolute_error(
        y_test,
        linear_pred
    )

    linear_rmse = np.sqrt(
        mean_squared_error(
            y_test,
            linear_pred
        )
    )

    linear_mape = _calculate_mape(
        y_test,
        linear_pred
    )

    results.append(
        {
            "Model": "Linear Regression",
            "MAE": linear_mae,
            "RMSE": linear_rmse,
            "MAPE": linear_mape
        }
    )

    # =====================================================
    # RANDOM FOREST
    # =====================================================

    rf_model = RandomForestRegressor(
        n_estimators=200,
        random_state=42,
        n_jobs=-1
    )

    rf_model.fit(
        X_train,
        y_train
    )

    rf_pred = rf_model.predict(
        X_test
    )

    rf_mae = mean_absolute_error(
        y_test,
        rf_pred
    )

    rf_rmse = np.sqrt(
        mean_squared_error(
            y_test,
            rf_pred
        )
    )

    rf_mape = _calculate_mape(
        y_test,
        rf_pred
    )

    results.append(
        {
            "Model": "Random Forest",
            "MAE": rf_mae,
            "RMSE": rf_rmse,
            "MAPE": rf_mape
        }
    )

    return (
        pd.DataFrame(results)
        .sort_values(
            "MAE"
        )
        .reset_index(drop=True)
    )


# =========================================================
# FORECAST USING LINEAR REGRESSION
# =========================================================

def _linear_forecast(
    monthly_data,
    metric_column,
    periods
):

    data = monthly_data.copy()

    data["Time"] = np.arange(
        len(data)
    )

    X = data[
        ["Time"]
    ]

    y = data[
        metric_column
    ]

    model = LinearRegression()

    model.fit(
        X,
        y
    )

    future_time = np.arange(
        len(data),
        len(data) + periods
    )

    predictions = model.predict(
        future_time.reshape(
            -1,
            1
        )
    )

    return predictions


# =========================================================
# FORECAST USING RANDOM FOREST
# =========================================================

def _random_forest_forecast(
    monthly_data,
    metric_column,
    periods
):

    data = monthly_data.copy()

    data["Time"] = np.arange(
        len(data)
    )

    X = data[
        ["Time"]
    ]

    y = data[
        metric_column
    ]

    model = RandomForestRegressor(
        n_estimators=300,
        random_state=42,
        n_jobs=-1
    )

    model.fit(
        X,
        y
    )

    future_time = np.arange(
        len(data),
        len(data) + periods
    )

    predictions = model.predict(
        future_time.reshape(
            -1,
            1
        )
    )

    return predictions


# =========================================================
# MAIN FORECAST FUNCTION
# =========================================================

def forecast_sales(
    df,
    periods=6,
    date_column=None,
    sales_column=None,
    metric_column=None
):

    # -----------------------------------------------------
    # Support both parameter names
    # -----------------------------------------------------

    if metric_column is None:

        metric_column = sales_column

    # -----------------------------------------------------
    # Validate periods
    # -----------------------------------------------------

    try:

        periods = int(periods)

    except Exception:

        periods = 6

    if periods < 1:

        raise ValueError(
            "Forecast periods must be at least 1."
        )

    # -----------------------------------------------------
    # Validate input
    # -----------------------------------------------------

    _validate_forecast_input(
        df,
        date_column,
        metric_column
    )

    # -----------------------------------------------------
    # Prepare monthly data
    # -----------------------------------------------------

    monthly_data = prepare_monthly_sales(
        df,
        date_column,
        metric_column
    )

    # -----------------------------------------------------
    # Minimum requirement
    # -----------------------------------------------------

    if len(monthly_data) < 2:

        raise ValueError(
            "At least 2 months of historical data "
            "are required for forecasting."
        )

    # =====================================================
    # MODEL SELECTION
    # =====================================================

    # For very small datasets, Linear Regression
    # is more stable.

    if len(monthly_data) < 6:

        predictions = _linear_forecast(
            monthly_data,
            metric_column,
            periods
        )

        selected_model = (
            "Linear Regression"
        )

    else:

        try:

            model_results = (
                evaluate_forecasting_models(
                    df,
                    date_column,
                    metric_column
                )
            )

            best_model = (
                model_results
                .iloc[0]["Model"]
            )

            if best_model == (
                "Random Forest"
            ):

                predictions = (
                    _random_forest_forecast(
                        monthly_data,
                        metric_column,
                        periods
                    )
                )

                selected_model = (
                    "Random Forest"
                )

            else:

                predictions = (
                    _linear_forecast(
                        monthly_data,
                        metric_column,
                        periods
                    )
                )

                selected_model = (
                    "Linear Regression"
                )

        except Exception:

            predictions = (
                _linear_forecast(
                    monthly_data,
                    metric_column,
                    periods
                )
            )

            selected_model = (
                "Linear Regression"
            )

    # =====================================================
    # HANDLE INVALID PREDICTIONS
    # =====================================================

    predictions = np.asarray(
        predictions,
        dtype=float
    )

    predictions = np.nan_to_num(
        predictions,
        nan=0.0,
        posinf=0.0,
        neginf=0.0
    )

    # -----------------------------------------------------
    # Prevent negative forecast for naturally
    # non-negative business metrics.
    # -----------------------------------------------------

    historical_values = (
        monthly_data[
            metric_column
        ]
        .dropna()
    )

    if (
        not historical_values.empty
        and (historical_values >= 0).all()
    ):

        predictions = np.maximum(
            predictions,
            0
        )

    # =====================================================
    # FUTURE DATES
    # =====================================================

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

    # =====================================================
    # FORECAST DATAFRAME
    # =====================================================

    forecast = pd.DataFrame(
        {
            date_column: future_dates,
            f"Forecast {metric_column}": predictions
        }
    )

    # =====================================================
    # RETURN
    # =====================================================

    return (
        monthly_data,
        forecast
    )