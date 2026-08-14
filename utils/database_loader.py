import pandas as pd

from sqlalchemy import text

from database.connection import get_engine


engine = get_engine()


def get_company_datasets(company_id):

    query = text("""
        SELECT
            dataset_id,
            dataset_name,
            file_name,
            row_count,
            uploaded_at
        FROM datasets
        WHERE company_id = :company_id
        ORDER BY uploaded_at DESC
    """)

    with engine.connect() as connection:

        result = connection.execute(
            query,
            {
                "company_id": company_id
            }
        )

        return result.mappings().all()


def load_dataset(dataset_id, company_id):

    query = text("""
        SELECT data_row
        FROM business_data
        WHERE dataset_id = :dataset_id
          AND company_id = :company_id
        ORDER BY data_id
    """)

    with engine.connect() as connection:

        result = connection.execute(
            query,
            {
                "dataset_id": dataset_id,
                "company_id": company_id
            }
        )

        rows = result.mappings().all()

    if not rows:
        return pd.DataFrame()

    data = [
        row["data_row"]
        for row in rows
    ]

    return pd.DataFrame(data)