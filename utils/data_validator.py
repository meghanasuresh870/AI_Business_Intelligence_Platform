import pandas as pd


def validate_dataset(df):

    errors = []
    warnings = []

    # =========================
    # EMPTY DATASET
    # =========================

    if df is None or df.empty:
        errors.append("Dataset is empty.")
        return {
            "valid": False,
            "errors": errors,
            "warnings": warnings
        }

    # =========================
    # ROW CHECK
    # =========================

    if len(df) < 10:
        warnings.append(
            "Dataset contains very few rows."
        )

    # =========================
    # COLUMN CHECK
    # =========================

    if len(df.columns) == 0:
        errors.append(
            "Dataset has no columns."
        )

    # =========================
    # DUPLICATE COLUMNS
    # =========================

    duplicate_columns = df.columns[
        df.columns.duplicated()
    ].tolist()

    if duplicate_columns:

        errors.append(
            f"Duplicate columns found: {duplicate_columns}"
        )

    # =========================
    # MISSING VALUES
    # =========================

    missing_columns = (
        df.isnull()
        .sum()
    )

    missing_columns = missing_columns[
        missing_columns > 0
    ]

    if not missing_columns.empty:

        warnings.append(
            f"Missing values found in "
            f"{len(missing_columns)} columns."
        )

    # =========================
    # DUPLICATE ROWS
    # =========================

    duplicate_rows = df.duplicated().sum()

    if duplicate_rows > 0:

        warnings.append(
            f"{duplicate_rows} duplicate rows found."
        )

    # =========================
    # RESULT
    # =========================

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings
    }