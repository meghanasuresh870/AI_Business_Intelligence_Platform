from utils.database_loader import get_company_datasets


company_id = 2

datasets = get_company_datasets(company_id)

print("ALL DATASETS:")
print()

for dataset in datasets:
    print(
        f"ID: {dataset['dataset_id']} | "
        f"Name: {dataset['dataset_name']} | "
        f"Rows: {dataset['row_count']}"
    )