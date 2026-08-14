from utils.database_loader import (
    get_company_datasets,
    load_dataset
)

from utils.data_validator import validate_dataset


company_id = 2


# Get datasets
datasets = get_company_datasets(company_id)


if not datasets:

    print("No datasets found.")

else:

    dataset_id = datasets[0]["dataset_id"]

    df = load_dataset(
        dataset_id=dataset_id,
        company_id=company_id
    )

    print("DATASET SHAPE:")
    print(df.shape)

    result = validate_dataset(df)

    print("\nVALID:")
    print(result["valid"])

    print("\nERRORS:")
    print(result["errors"])

    print("\nWARNINGS:")
    print(result["warnings"])