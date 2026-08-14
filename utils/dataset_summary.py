def get_dataset_summary(df):

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(
            df.isnull().sum().sum()
        ),
        "duplicate_rows": int(
            df.duplicated().sum()
        ),
        "numeric_columns": len(
            df.select_dtypes(
                include="number"
            ).columns
        ),
        "categorical_columns": len(
            df.select_dtypes(
                include="object"
            ).columns
        )
    }