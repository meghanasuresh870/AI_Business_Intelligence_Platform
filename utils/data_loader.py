import pandas as pd

from sqlalchemy import text

from database.connection import get_engine


engine = get_engine()


# =========================================================
# GET COMPANY DATASETS
# =========================================================

def get_company_datasets(company_id):

    with engine.connect() as connection:

        result = connection.execute(
            text("""
                SELECT
                    dataset_id,
                    dataset_name,
                    file_name,
                    row_count,
                    uploaded_at
                FROM datasets
                WHERE company_id = :company_id
                ORDER BY uploaded_at DESC
            """),
            {
                "company_id": company_id
            }
        )

        datasets = []

        for row in result:

            datasets.append({
                "dataset_id": row.dataset_id,
                "dataset_name": row.dataset_name,
                "file_name": row.file_name,
                "row_count": row.row_count,
                "uploaded_at": row.uploaded_at
            })

    return datasets


# =========================================================
# LOAD SELECTED DATASET FROM POSTGRESQL
# =========================================================

def load_dataset(dataset_id, company_id):

    with engine.connect() as connection:

        result = connection.execute(
            text("""
                SELECT data_row
                FROM business_data
                WHERE dataset_id = :dataset_id
                  AND company_id = :company_id
                ORDER BY row_id
            """),
            {
                "dataset_id": dataset_id,
                "company_id": company_id
            }
        )

        rows = [row[0] for row in result]

    if not rows:
        return pd.DataFrame()

    return pd.DataFrame(rows)


# =========================================================
# LEGACY CSV LOADER
# =========================================================

def load_data(file_path):

    return pd.read_csv(
        file_path,
        encoding="latin1"
    )