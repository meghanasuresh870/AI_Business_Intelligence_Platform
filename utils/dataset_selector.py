import streamlit as st

from utils.database_loader import (
    get_user_datasets,
    load_dataset,
)


# =========================================================
# DATASET SELECTOR
# =========================================================

def show_dataset_selector(user_id):
    """
    Display datasets uploaded by the currently
    logged-in user.

    Dataset ownership is based ONLY on user_id.

    Company ID is NOT required for dataset access.
    This supports:
        - Students
        - Individual users
        - Analysts
        - Professionals
        - Business users
    """

    # =====================================================
    # VALIDATE LOGIN
    # =====================================================

    if user_id is None:

        st.warning(
            "⚠️ Please login to access your datasets."
        )

        return None

    # =====================================================
    # GET DATASETS FOR CURRENT USER
    # =====================================================

    try:

        datasets = get_user_datasets(
            user_id=user_id
        )

    except Exception as e:

        st.error(
            f"❌ Unable to retrieve your datasets: {e}"
        )

        return None

    # =====================================================
    # NO DATASETS
    # =====================================================

    if not datasets:

        st.info(
            "📂 No dataset available yet."
        )

        st.markdown(
            """
            ### 🚀 Get Started

            Upload your own **CSV or Excel dataset**
            using the upload section below.

            You can use this platform as a:

            - 🎓 Student
            - 👨‍💻 Individual user
            - 📊 Data Analyst
            - 💼 Professional
            - 🏢 Business user
            """
        )

        return None

    # =====================================================
    # CREATE DATASET OPTIONS
    # =====================================================

    dataset_options = {}

    for dataset in datasets:

        dataset_id = dataset.get(
            "dataset_id"
        )

        dataset_name = dataset.get(
            "dataset_name",
            "Unnamed Dataset"
        )

        if dataset_id is not None:

            dataset_options[
                dataset_id
            ] = dataset_name

    # =====================================================
    # SAFETY CHECK
    # =====================================================

    if not dataset_options:

        st.warning(
            "⚠️ No valid datasets were found "
            "for your account."
        )

        return None

    # =====================================================
    # DATASET SELECTION
    # =====================================================

    selected_dataset_id = st.selectbox(
        "📊 Select Dataset",
        options=list(
            dataset_options.keys()
        ),
        format_func=lambda dataset_id: (
            dataset_options.get(
                dataset_id,
                "Dataset"
            )
        ),
        key="selected_dataset_id",
    )

    # =====================================================
    # LOAD SELECTED DATASET
    # =====================================================

    try:

        df = load_dataset(
            dataset_id=selected_dataset_id,
            user_id=user_id,
        )

    except Exception as e:

        st.error(
            f"❌ Error loading selected dataset: {e}"
        )

        return None

    # =====================================================
    # VALIDATE LOADED DATASET
    # =====================================================

    if df is None:

        st.error(
            "❌ The selected dataset could not be loaded."
        )

        return None

    if df.empty:

        st.error(
            "❌ The selected dataset is empty."
        )

        return None

    # =====================================================
    # SAVE DATASET ID IN SESSION
    # =====================================================

    st.session_state[
        "dataset_id"
    ] = selected_dataset_id

    # =====================================================
    # FIND SELECTED DATASET INFORMATION
    # =====================================================

    selected_dataset = next(
        (
            dataset
            for dataset in datasets
            if dataset.get("dataset_id")
            == selected_dataset_id
        ),
        None,
    )

    # =====================================================
    # DISPLAY DATASET INFORMATION
    # =====================================================

    if selected_dataset:

        file_name = selected_dataset.get(
            "file_name"
        )

        if not file_name:

            file_name = selected_dataset.get(
                "dataset_name",
                "Dataset"
            )

        row_count = selected_dataset.get(
            "row_count"
        )

        if row_count is None:

            row_count = len(df)

        st.caption(
            f"📁 {file_name} | "
            f"📊 {int(row_count):,} rows"
        )

    else:

        st.caption(
            f"📊 {len(df):,} rows"
        )

    # =====================================================
    # RETURN DATAFRAME
    # =====================================================

    return df