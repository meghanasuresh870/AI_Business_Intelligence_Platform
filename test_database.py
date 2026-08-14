from utils.database_loader import (
    get_company_datasets,
    load_dataset
)


company_id = 2

datasets = get_company_datasets(company_id)

print("\nDATASETS:")

for dataset in datasets:
    print(dataset)


if datasets:

    dataset_id = datasets[0]["dataset_id"]

    df = load_dataset(
        dataset_id=dataset_id,
        company_id=company_id
    )

    print("\nLOADED DATA:")

    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

else:

    print("\nNo datasets found for company_id =", company_id)