import streamlit as st

from utils.database_loader import (
    get_company_datasets,
    load_dataset
)


def show_dataset_selector(company_id):

    datasets = get_company_datasets(company_id)

    if not datasets:

        st.warning(
            "No datasets available for this company."
        )

        return None

    dataset_options = {
        dataset["dataset_id"]: dataset["dataset_name"]
        for dataset in datasets
    }

    selected_dataset_id = st.selectbox(
        "📊 Select Dataset",
        list(dataset_options.keys()),
        format_func=lambda x: dataset_options[x]
    )

    df = load_dataset(
        dataset_id=selected_dataset_id,
        company_id=company_id
    )

    st.session_state["dataset_id"] = selected_dataset_id

    return df