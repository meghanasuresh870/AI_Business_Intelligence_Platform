from utils.database_loader import (
    get_company_datasets,
    load_dataset
)

from utils.column_detector import detect_columns


company_id = 2

datasets = get_company_datasets(company_id)

if not datasets:

    print("No datasets found.")

else:

    dataset_id = datasets[0]["dataset_id"]

    df = load_dataset(
        dataset_id=dataset_id,
        company_id=company_id
    )

    columns = detect_columns(df)

    print("DATE COLUMNS:")
    print(columns["date"])

    print("\nNUMERIC COLUMNS:")
    print(columns["numeric"])

    print("\nCATEGORICAL COLUMNS:")
    print(columns["categorical"])