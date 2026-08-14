import pandas as pd


# =========================================================
# COLUMN DETECTOR
# =========================================================

def detect_columns(df):

    date_columns = []
    numeric_columns = []
    categorical_columns = []

    # =====================================================
    # DATE COLUMN NAME KEYWORDS
    # =====================================================

    date_name_keywords = [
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
        "ship date",
        "dob",
        "birth date",
        "timestamp"
    ]

    # =====================================================
    # TIME-ONLY COLUMN NAMES
    # =====================================================

    time_name_keywords = [
        "time",
        "sale time",
        "order time",
        "transaction time",
        "created time",
        "updated time"
    ]

    # =====================================================
    # HELPER / FEATURE COLUMNS
    #
    # These are numeric technically, but should NOT be
    # treated as business metrics for forecasting.
    # =====================================================

    helper_numeric_columns = {
        "year",
        "month",
        "quarter",
        "day",
        "week",
        "week number",
        "month number",
        "day of week",
        "day of month",
        "shipping days"
    }

    # =====================================================
    # LOOP THROUGH COLUMNS
    # =====================================================

    for column in df.columns:

        series = df[column]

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

        # =================================================
        # NUMERIC COLUMNS
        # =================================================

        if pd.api.types.is_numeric_dtype(series):

            numeric_columns.append(column)

            continue

        # =================================================
        # ALREADY DATETIME
        # =================================================

        if pd.api.types.is_datetime64_any_dtype(series):

            if any(
                keyword == column_name
                or keyword in column_name
                for keyword in time_name_keywords
            ):

                categorical_columns.append(column)

            else:

                date_columns.append(column)

            continue

        # =================================================
        # TIME-ONLY COLUMN
        # =================================================

        is_time_column = any(
            keyword == column_name
            or keyword in column_name
            for keyword in time_name_keywords
        )

        if is_time_column:

            categorical_columns.append(column)

            continue

        # =================================================
        # DATE-NAMED COLUMN
        # =================================================

        is_date_named_column = any(
            keyword == column_name
            or keyword in column_name
            for keyword in date_name_keywords
        )

        # =================================================
        # TRY DATE CONVERSION
        # =================================================

        converted = pd.to_datetime(
            series,
            errors="coerce"
        )

        valid_ratio = converted.notna().mean()

        # =================================================
        # DATE DECISION
        # =================================================

        if (
            is_date_named_column
            and valid_ratio >= 0.5
        ):

            date_columns.append(column)

        else:

            categorical_columns.append(column)

    # =====================================================
    # REMOVE DUPLICATES
    # =====================================================

    date_columns = list(
        dict.fromkeys(date_columns)
    )

    numeric_columns = list(
        dict.fromkeys(numeric_columns)
    )

    categorical_columns = list(
        dict.fromkeys(categorical_columns)
    )

    # =====================================================
    # BUSINESS NUMERIC COLUMNS
    #
    # Remove automatically generated technical columns
    # from the numeric list used by dynamic UI.
    # =====================================================

    business_numeric_columns = []

    helper_numeric_found = []

    for column in numeric_columns:

        normalized_name = (
            str(column)
            .strip()
            .lower()
            .replace("_", " ")
            .replace("-", " ")
        )

        normalized_name = " ".join(
            normalized_name.split()
        )

        if normalized_name in helper_numeric_columns:

            helper_numeric_found.append(column)

        else:

            business_numeric_columns.append(column)

    # =====================================================
    # RETURN
    # =====================================================

    return {
        "date": date_columns,

        # All actual numeric columns
        "numeric": numeric_columns,

        # Business-use numeric columns
        "business_numeric": business_numeric_columns,

        # Technical/helper numeric columns
        "helper_numeric": helper_numeric_found,

        "categorical": categorical_columns
    }