from utils.database_loader import (
    get_company_datasets,
    load_dataset
)

from utils.dynamic_kpi import calculate_dynamic_kpis


company_id = 2

datasets = get_company_datasets(company_id)

dataset_id = datasets[0]["dataset_id"]

df = load_dataset(
    dataset_id=dataset_id,
    company_id=company_id
)

kpis = calculate_dynamic_kpis(df)

print("DYNAMIC KPIs:")
print(kpis)