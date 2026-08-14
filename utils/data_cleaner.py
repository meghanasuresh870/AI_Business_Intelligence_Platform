import pandas as pd


def clean_data(df):
    """
    Clean a business dataset dynamically.

    Supports datasets with different column structures.
    Does not assume that Ship Date, Profit, Region, etc.
    are always present.
    """

    # Work on a copy so the original dataframe is not modified
    df = df.copy()

    # =========================================================
    # REMOVE COMPLETELY EMPTY ROWS / COLUMNS
    # =========================================================

    df = df.dropna(how="all")
    df = df.dropna(axis=1, how="all")

    # =========================================================
    # REMOVE DUPLICATE ROWS
    # =========================================================

    df = df.drop_duplicates()

    # =========================================================
    # CLEAN COLUMN NAMES
    # =========================================================

    df.columns = (
        df.columns
        .astype(str)
        .str.strip()
    )

    # =========================================================
    # DATE COLUMNS
    # =========================================================

    # Order Date
    if "Order Date" in df.columns:

        df["Order Date"] = pd.to_datetime(
            df["Order Date"],
            errors="coerce"
        )

    # Ship Date
    # Only process if the dataset actually contains it
    if "Ship Date" in df.columns:

        df["Ship Date"] = pd.to_datetime(
            df["Ship Date"],
            errors="coerce"
        )

    # =========================================================
    # SHIPPING DAYS
    # =========================================================

    # Only calculate when BOTH dates exist
    if (
        "Order Date" in df.columns
        and "Ship Date" in df.columns
    ):

        df["Shipping Days"] = (
            df["Ship Date"] - df["Order Date"]
        ).dt.days

    # =========================================================
    # NUMERIC COLUMNS
    # =========================================================

    numeric_columns = [
        "Sales",
        "Profit",
        "Quantity",
        "Discount",
        "Postal Code"
    ]

    for column in numeric_columns:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

    # =========================================================
    # REMOVE INVALID SHIPPING DAYS
    # =========================================================

    if "Shipping Days" in df.columns:

        df.loc[
            df["Shipping Days"] < 0,
            "Shipping Days"
        ] = pd.NA

    # =========================================================
    # CREATE BASIC DATE FEATURES
    # =========================================================

    if "Order Date" in df.columns:

        valid_dates = df["Order Date"].notna()

        df.loc[valid_dates, "Year"] = (
            df.loc[valid_dates, "Order Date"].dt.year
        )

        df.loc[valid_dates, "Month"] = (
            df.loc[valid_dates, "Order Date"].dt.month
        )

        df.loc[valid_dates, "Quarter"] = (
            df.loc[valid_dates, "Order Date"].dt.quarter
        )

        df.loc[valid_dates, "Day"] = (
            df.loc[valid_dates, "Order Date"].dt.day
        )

        df.loc[valid_dates, "Month Name"] = (
            df.loc[valid_dates, "Order Date"].dt.month_name()
        )

    # =========================================================
    # RESET INDEX
    # =========================================================

    df = df.reset_index(drop=True)

    return df