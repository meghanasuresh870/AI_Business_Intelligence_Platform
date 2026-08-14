import pandas as pd


# =========================================================
# DATASET PROFILE
# =========================================================

def get_dataset_profile(df):

    # Make a copy so original dataframe is not modified
    data = df.copy()

    # =====================================================
    # BASIC INFORMATION
    # =====================================================

    rows = len(data)

    columns = len(data.columns)

    missing_values = int(
        data.isnull().sum().sum()
    )

    duplicate_rows = int(
        data.duplicated().sum()
    )

    # =====================================================
    # COLUMN TYPES
    # =====================================================

    numeric_columns = 0
    categorical_columns = 0
    date_columns = 0

    # =====================================================
    # DETECT COLUMNS
    # =====================================================

    for column in data.columns:

        series = data[column]

        column_name = (
            str(column)
            .strip()
            .lower()
            .replace("_", " ")
            .replace("-", " ")
        )

        column_name = " ".join(
            column_name.split()
        )

        # -------------------------------------------------
        # NUMERIC
        # -------------------------------------------------

        if pd.api.types.is_numeric_dtype(series):

            numeric_columns += 1

            continue

        # -------------------------------------------------
        # ALREADY DATETIME
        # -------------------------------------------------

        if pd.api.types.is_datetime64_any_dtype(series):

            # Do not count time-only columns as dates
            if "time" not in column_name:

                date_columns += 1

            else:

                categorical_columns += 1

            continue

        # -------------------------------------------------
        # TIME-ONLY COLUMN
        # -------------------------------------------------

        if (
            column_name == "time"
            or column_name.endswith(" time")
            or "time" in column_name
        ):

            categorical_columns += 1

            continue

        # -------------------------------------------------
        # DATE NAME DETECTION
        # -------------------------------------------------

        date_keywords = [
            "date",
            "order date",
            "sale date",
            "sales date",
            "transaction date",
            "invoice date",
            "purchase date",
            "created date",
            "updated date",
            "delivery date",
            "ship date"
        ]

        is_date_column = any(
            keyword == column_name
            or keyword in column_name
            for keyword in date_keywords
        )

        # -------------------------------------------------
        # TRY DATE CONVERSION
        # -------------------------------------------------

        if is_date_column:

            converted = pd.to_datetime(
                series,
                errors="coerce"
            )

            valid_ratio = (
                converted.notna().mean()
            )

            if valid_ratio >= 0.5:

                date_columns += 1

                continue

        # -------------------------------------------------
        # CATEGORICAL
        # -------------------------------------------------

        categorical_columns += 1

    # =====================================================
    # RETURN PROFILE
    # =====================================================

    profile = {

        "rows": rows,

        "columns": columns,

        "missing_values": missing_values,

        "duplicate_rows": duplicate_rows,

        "numeric_columns": numeric_columns,

        "categorical_columns": categorical_columns,

        "date_columns": date_columns
    }

    return profile