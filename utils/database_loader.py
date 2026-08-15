# User-based dataset access - v2

import pandas as pd
from sqlalchemy import text

from database.connection import get_engine


engine = get_engine()


# =========================================================
# GET USER DATASETS
# =========================================================

def get_user_datasets(user_id):
    """
    Return all datasets uploaded by the currently
    logged-in user.

    Dataset ownership is based on uploaded_by.
    Company ID is not used.
    """

    if user_id is None:
        return []

    query = text("""
        SELECT
            dataset_id,
            dataset_name,
            file_name,
            row_count,
            uploaded_at
        FROM datasets
        WHERE uploaded_by = :user_id
        ORDER BY uploaded_at DESC
    """)

    with engine.connect() as connection:

        result = connection.execute(
            query,
            {
                "user_id": user_id
            }
        )

        return result.mappings().all()


# =========================================================
# LOAD SELECTED USER DATASET
# =========================================================

def load_dataset(dataset_id, user_id):
    """
    Load a dataset only if it belongs to the
    currently logged-in user.

    This prevents one user from accessing
    another user's dataset.
    """

    if dataset_id is None:
        return pd.DataFrame()

    if user_id is None:
        return pd.DataFrame()

    query = text("""
        SELECT
            bd.data_row
        FROM business_data AS bd

        INNER JOIN datasets AS d
            ON bd.dataset_id = d.dataset_id

        WHERE bd.dataset_id = :dataset_id
          AND d.uploaded_by = :user_id

        ORDER BY bd.data_id
    """)

    with engine.connect() as connection:

        result = connection.execute(
            query,
            {
                "dataset_id": dataset_id,
                "user_id": user_id
            }
        )

        rows = result.mappings().all()

    # =====================================================
    # NO DATA
    # =====================================================

    if not rows:
        return pd.DataFrame()

    # =====================================================
    # CONVERT JSONB ROWS TO DATAFRAME
    # =====================================================

    data = [
        row["data_row"]
        for row in rows
    ]

    df = pd.DataFrame(data)

    return df