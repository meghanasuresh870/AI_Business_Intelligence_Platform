import pandas as pd


def prepare_date_analysis(df, date_column):

    data = df.copy()

    data[date_column] = pd.to_datetime(
        data[date_column],
        errors="coerce"
    )

    data = data.dropna(
        subset=[date_column]
    )

    data["Year"] = data[date_column].dt.year
    data["Month"] = data[date_column].dt.month
    data["Month Name"] = data[date_column].dt.month_name()

    return data