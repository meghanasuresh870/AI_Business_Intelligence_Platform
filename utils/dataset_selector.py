import streamlit as st

from utils.database_loader import (
    get_company_datasets,
    load_dataset
)


# =========================================================
# DATASET SELECTOR
# =========================================================

def show_dataset_selector(company_id):

    # -----------------------------------------------------
    # GET DATASETS FOR CURRENT COMPANY
    # -----------------------------------------------------

    datasets = get_company_datasets(company_id)

    if not datasets:

        st.warning(
            "⚠️ No datasets available for this company."
        )

        return None

    # -----------------------------------------------------
    # CREATE DISPLAY OPTIONS
    # -----------------------------------------------------

    dataset_options = {
        dataset["dataset_id"]: (
            f'{dataset["dataset_name"]} '
            f'({dataset["row_count"]:,} rows)'
        )
        for dataset in datasets
    }

    # -----------------------------------------------------
    # DATASET SELECTBOX
    # -----------------------------------------------------

    selected_dataset_id = st.selectbox(
        "📊 Select Dataset",
        options=list(dataset_options.keys()),
        format_func=lambda dataset_id: dataset_options[dataset_id]
    )

    # -----------------------------------------------------
    # LOAD SELECTED DATASET
    # -----------------------------------------------------

    try:

        df = load_dataset(
            dataset_id=selected_dataset_id,
            company_id=company_id
        )

        if df is None or df.empty:

            st.error(
                "❌ Selected dataset is empty."
            )

            return None

        # -------------------------------------------------
        # SAVE SELECTED DATASET IN SESSION
        # -------------------------------------------------

        st.session_state["dataset_id"] = selected_dataset_id

        # -------------------------------------------------
        # DATASET INFORMATION
        # -------------------------------------------------

        selected_dataset = next(
            (
                dataset
                for dataset in datasets
                if dataset["dataset_id"] == selected_dataset_id
            ),
            None
        )

        if selected_dataset:

            st.caption(
                f"📁 {selected_dataset['file_name']}  |  "
                f"📊 {selected_dataset['row_count']:,} rows"
            )

        return df

    except Exception as e:

        st.error(
            f"❌ Error loading dataset: {e}"
        )

        return None