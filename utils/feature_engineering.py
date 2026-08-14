import pandas as pd


def create_features(df):
    """
    Create date-based features dynamically.
    Works with datasets that may or may not have Ship Date.
    """

    df = df.copy()

    # =========================================================
    # DATE FEATURES FROM ORDER DATE
    # =========================================================

    if "Order Date" in df.columns:

        # Make sure Order Date is datetime
        df["Order Date"] = pd.to_datetime(
            df["Order Date"],
            errors="coerce"
        )

        df["Year"] = df["Order Date"].dt.year

        df["Month"] = df["Order Date"].dt.month

        df["Month Name"] = (
            df["Order Date"].dt.month_name()
        )

        df["Quarter"] = (
            df["Order Date"].dt.quarter
        )

        df["Day"] = (
            df["Order Date"].dt.day
        )

    # =========================================================
    # SHIPPING DAYS
    # =========================================================

    # Only create Shipping Days when both dates exist
    if (
        "Order Date" in df.columns
        and "Ship Date" in df.columns
    ):

        df["Ship Date"] = pd.to_datetime(
            df["Ship Date"],
            errors="coerce"
        )

        df["Shipping Days"] = (
            df["Ship Date"] - df["Order Date"]
        ).dt.days

    return df