import pandas as pd
import numpy as np

from sqlalchemy import text

from database.connection import get_engine


engine = get_engine()


# =========================================================
# CONVERT DATAFRAME VALUES TO JSON-SAFE VALUES
# =========================================================

def _make_json_safe(value):

    if pd.isna(value):
        return None

    if isinstance(value, (np.integer,)):
        return int(value)

    if isinstance(value, (np.floating,)):
        return float(value)

    if isinstance(value, (np.bool_,)):
        return bool(value)

    if isinstance(value, (pd.Timestamp,)):
        return value.isoformat()

    return value


# =========================================================
# SAVE DATASET
# =========================================================

def save_dataset(
    df,
    user_id,
    dataset_name,
    file_name
):
    """
    Save a dataset for the currently logged-in user.

    Dataset ownership is based on uploaded_by (user_id).

    Company ID is not used for dataset ownership.
    This allows students, individual users, analysts,
    professionals, and company users to upload datasets.
    """

    # =====================================================
    # VALIDATE DATASET
    # =====================================================

    if df is None or df.empty:
        raise ValueError(
            "Cannot save an empty dataset."
        )

    if user_id is None:
        raise ValueError(
            "User authentication is required "
            "to save a dataset."
        )

    if not dataset_name or not dataset_name.strip():
        raise ValueError(
            "Dataset name cannot be empty."
        )

    if not file_name or not file_name.strip():
        raise ValueError(
            "File name cannot be empty."
        )

    # =====================================================
    # DATABASE TRANSACTION
    # =====================================================

    with engine.begin() as connection:

        # =================================================
        # CHECK DUPLICATE DATASET FOR SAME USER
        # =================================================

        existing_dataset = connection.execute(
            text("""
                SELECT dataset_id
                FROM datasets
                WHERE uploaded_by = :user_id
                  AND file_name = :file_name
                LIMIT 1
            """),
            {
                "user_id": user_id,
                "file_name": file_name
            }
        ).scalar()

        if existing_dataset is not None:

            raise ValueError(
                f"Dataset '{file_name}' already exists "
                f"for this user."
            )

        # =================================================
        # CREATE DATASET RECORD
        # =================================================

        result = connection.execute(
            text("""
                INSERT INTO datasets (
                    uploaded_by,
                    dataset_name,
                    file_name,
                    row_count
                )
                VALUES (
                    :uploaded_by,
                    :dataset_name,
                    :file_name,
                    :row_count
                )
                RETURNING dataset_id
            """),
            {
                "uploaded_by": user_id,
                "dataset_name": dataset_name.strip(),
                "file_name": file_name,
                "row_count": len(df)
            }
        )

        dataset_id = result.scalar()

        # =================================================
        # SAVE DATA ROWS
        # =================================================

        for _, row in df.iterrows():

            row_data = {
                str(column): _make_json_safe(value)
                for column, value in row.items()
            }

            connection.execute(
                text("""
                    INSERT INTO business_data (
                        dataset_id,
                        data_row
                    )
                    VALUES (
                        :dataset_id,
                        CAST(:data_row AS JSONB)
                    )
                """),
                {
                    "dataset_id": dataset_id,
                    "data_row": pd.Series(
                        row_data
                    ).to_json()
                }
            )

    return dataset_id