import pandas as pd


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

    column = " ".join(column.split())

    return column


# =========================================================
# FIND BUSINESS COLUMN
# =========================================================

def _find_column(df, possible_names):

    normalized_columns = {
        _normalize_column_name(col): col
        for col in df.columns
    }

    for name in possible_names:

        normalized_name = _normalize_column_name(name)

        if normalized_name in normalized_columns:

            return normalized_columns[normalized_name]

    return None


# =========================================================
# DETECT SALES ANOMALIES
# =========================================================

def detect_sales_anomalies(
    df,
    threshold=50,
    date_column=None,
    sales_column=None
):
    """
    Detect unusual month-to-month changes
    in a sales/revenue metric.

    Works with different business datasets
    by automatically detecting date and
    sales/revenue columns.
    """

    # =====================================================
    # EMPTY DATASET
    # =====================================================

    if df is None or df.empty:

        return (
            pd.DataFrame(),
            pd.DataFrame()
        )

    data = df.copy()

    # =====================================================
    # FIND DATE COLUMN
    # =====================================================

    if date_column is None:

        date_column = _find_column(
            data,
            [
                "Order Date",
                "Sale Date",
                "Sales Date",
                "Transaction Date",
                "Invoice Date",
                "Purchase Date",
                "Created Date",
                "Updated Date",
                "Delivery Date",
                "Ship Date",
                "Date"
            ]
        )

    # =====================================================
    # FIND SALES COLUMN
    # =====================================================

    if sales_column is None:

        sales_column = _find_column(
            data,
            [
                "Sales",
                "Sale",
                "Total Sales",
                "Total Sale",
                "Revenue",
                "Total Revenue",
                "Amount",
                "Total Amount"
            ]
        )

    # =====================================================
    # VALIDATION
    # =====================================================

    if not date_column:

        raise ValueError(
            "No date column available for "
            "sales anomaly detection."
        )

    if not sales_column:

        raise ValueError(
            "No sales/revenue column available "
            "for sales anomaly detection."
        )

    if date_column not in data.columns:

        raise ValueError(
            f"Date column '{date_column}' "
            "not found in dataset."
        )

    if sales_column not in data.columns:

        raise ValueError(
            f"Sales column '{sales_column}' "
            "not found in dataset."
        )

    # =====================================================
    # CONVERT DATE
    # =====================================================

    data[date_column] = pd.to_datetime(
        data[date_column],
        errors="coerce"
    )

    # =====================================================
    # CONVERT SALES
    # =====================================================

    data[sales_column] = pd.to_numeric(
        data[sales_column],
        errors="coerce"
    )

    # =====================================================
    # REMOVE INVALID DATA
    # =====================================================

    data = data.dropna(
        subset=[
            date_column,
            sales_column
        ]
    )

    if data.empty:

        raise ValueError(
            "No valid date/sales data available "
            "for anomaly detection."
        )

    # =====================================================
    # MONTHLY SALES
    # =====================================================

    monthly_sales = (
        data
        .groupby(
            data[date_column].dt.to_period("M")
        )[sales_column]
        .sum()
        .reset_index()
    )

    # =====================================================
    # CONVERT PERIOD TO DATE
    # =====================================================

    monthly_sales[date_column] = (
        monthly_sales[date_column]
        .dt.to_timestamp()
    )

    # =====================================================
    # MONTH-TO-MONTH CHANGE
    # =====================================================

    change_column = (
        f"{sales_column} Change %"
    )

    monthly_sales[change_column] = (
        monthly_sales[sales_column]
        .pct_change()
        * 100
    )

    # =====================================================
    # ANOMALY FLAG
    # =====================================================

    monthly_sales["Is Anomaly"] = (
        monthly_sales[change_column]
        .abs()
        > threshold
    )

    # =====================================================
    # REMOVE FIRST MONTH
    # =====================================================

    anomalies = monthly_sales[
        monthly_sales[change_column].notna()
        & monthly_sales["Is Anomaly"]
    ].copy()

    return (
        monthly_sales,
        anomalies
    )