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
    company_id,
    user_id,
    dataset_name,
    file_name
):

    # =====================================================
    # VALIDATE DATASET
    # =====================================================

    if df is None or df.empty:
        raise ValueError(
            "Cannot save an empty dataset."
        )

    # =====================================================
    # DATABASE TRANSACTION
    # =====================================================

    with engine.begin() as connection:

        # =================================================
        # CHECK FOR DUPLICATE DATASET
        # =================================================

        existing_dataset = connection.execute(
            text("""
                SELECT dataset_id
                FROM datasets
                WHERE company_id = :company_id
                  AND file_name = :file_name
                LIMIT 1
            """),
            {
                "company_id": company_id,
                "file_name": file_name
            }
        ).scalar()

        if existing_dataset is not None:

            raise ValueError(
                f"Dataset '{file_name}' already exists "
                f"for this company."
            )

        # =================================================
        # CREATE DATASET RECORD
        # =================================================

        result = connection.execute(
            text("""
                INSERT INTO datasets (
                    company_id,
                    uploaded_by,
                    dataset_name,
                    file_name,
                    row_count
                )
                VALUES (
                    :company_id,
                    :uploaded_by,
                    :dataset_name,
                    :file_name,
                    :row_count
                )
                RETURNING dataset_id
            """),
            {
                "company_id": company_id,
                "uploaded_by": user_id,
                "dataset_name": dataset_name,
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
                        company_id,
                        data_row
                    )
                    VALUES (
                        :dataset_id,
                        :company_id,
                        CAST(:data_row AS JSONB)
                    )
                """),
                {
                    "dataset_id": dataset_id,
                    "company_id": company_id,
                    "data_row": pd.Series(
                        row_data
                    ).to_json()
                }
            )

    return dataset_id