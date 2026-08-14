from utils.database_loader import (
    get_company_datasets,
    load_dataset
)


company_id = 2


# =========================
# GET COMPANY DATASETS
# =========================

datasets = get_company_datasets(company_id)

print("AVAILABLE DATASETS:")
print(datasets)


# =========================
# LOAD DATASET
# =========================

if datasets:

    dataset_id = datasets[0]["dataset_id"]

    print("\nDATASET ID:")
    print(dataset_id)

    df = load_dataset(
        dataset_id=dataset_id,
        company_id=company_id
    )

    print("\nDATASET:")
    print(df.head())

    print("\nSHAPE:")
    print(df.shape)

else:

    print("No datasets found.")