import pandas as pd
import numpy as np


# =========================================================
# DYNAMIC ANOMALY DETECTION
# =========================================================

def detect_dynamic_anomalies(
    df,
    date_column,
    value_column,
    threshold=2
):

    # =====================================================
    # VALIDATION
    # =====================================================

    if df is None or df.empty:

        return (
            pd.DataFrame(),
            pd.DataFrame()
        )

    if not date_column:

        raise ValueError(
            "Date column is required."
        )

    if not value_column:

        raise ValueError(
            "Numeric metric column is required."
        )

    if date_column not in df.columns:

        raise ValueError(
            f"Date column '{date_column}' "
            "not found in dataset."
        )

    if value_column not in df.columns:

        raise ValueError(
            f"Metric column '{value_column}' "
            "not found in dataset."
        )

    # =====================================================
    # COPY DATA
    # =====================================================

    data = df[
        [date_column, value_column]
    ].copy()

    # =====================================================
    # CONVERT DATE
    # =====================================================

    data[date_column] = pd.to_datetime(
        data[date_column],
        errors="coerce"
    )

    # =====================================================
    # CONVERT NUMERIC METRIC
    # =====================================================

    data[value_column] = pd.to_numeric(
        data[value_column],
        errors="coerce"
    )

    # =====================================================
    # REMOVE INVALID VALUES
    # =====================================================

    data = data.dropna(
        subset=[
            date_column,
            value_column
        ]
    )

    if data.empty:

        raise ValueError(
            "No valid date and numeric data "
            "available for anomaly detection."
        )

    # =====================================================
    # MONTHLY AGGREGATION
    # =====================================================

    monthly = (
        data
        .groupby(
            data[date_column].dt.to_period("M")
        )[value_column]
        .sum()
        .reset_index()
    )

    monthly[date_column] = (
        monthly[date_column]
        .dt.to_timestamp()
    )

    # =====================================================
    # MONTH-TO-MONTH CHANGE
    # =====================================================

    monthly["Change %"] = (
        monthly[value_column]
        .pct_change()
        * 100
    )

    # =====================================================
    # Z-SCORE
    # =====================================================

    change_values = (
        monthly["Change %"]
        .replace(
            [np.inf, -np.inf],
            np.nan
        )
    )

    mean_change = change_values.mean()
    std_change = change_values.std()

    # -----------------------------------------------------
    # Prevent division by zero
    # -----------------------------------------------------

    if (
        pd.isna(std_change)
        or std_change == 0
    ):

        monthly["Z Score"] = 0.0

    else:

        monthly["Z Score"] = (
            (
                monthly["Change %"]
                - mean_change
            )
            / std_change
        )

    # =====================================================
    # ANOMALY DETECTION
    # =====================================================

    monthly["Is Anomaly"] = (
        monthly["Z Score"]
        .abs()
        >= threshold
    )

    # =====================================================
    # REMOVE FIRST MONTH
    # =====================================================

    anomalies = monthly[
        monthly["Is Anomaly"]
        &
        monthly["Change %"].notna()
    ].copy()

    # =====================================================
    # SORT ANOMALIES
    # =====================================================

    anomalies = anomalies.sort_values(
        by="Z Score",
        key=lambda x: x.abs(),
        ascending=False
    )

    return (
        monthly,
        anomalies
    )