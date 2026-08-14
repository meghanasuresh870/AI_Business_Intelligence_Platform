import streamlit as st
import pandas as pd
import io

from utils.dataset_manager import save_dataset


def show_dataset_upload():

    st.subheader("📂 Upload Business Dataset")

    uploaded_file = st.file_uploader(
        "Upload CSV or Excel file",
        type=["csv", "xlsx"]
    )

    if uploaded_file is None:
        return

    try:

        # =========================
        # READ CSV
        # =========================

        if uploaded_file.name.lower().endswith(".csv"):

            file_bytes = uploaded_file.getvalue()

            # Decode CSV using latin1
            file_text = file_bytes.decode("latin1")

            df = pd.read_csv(
                io.StringIO(file_text)
            )

        # =========================
        # READ EXCEL
        # =========================

        else:

            df = pd.read_excel(uploaded_file)

        # =========================
        # FILE INFORMATION
        # =========================

        st.success(
            f"File loaded successfully: {uploaded_file.name}"
        )

        st.write(f"Rows: {len(df)}")
        st.write(f"Columns: {len(df.columns)}")

        # =========================
        # PREVIEW
        # =========================

        st.subheader("📋 Data Preview")

        st.dataframe(
            df.head(10),
            use_container_width=True
        )

        # =========================
        # DATASET NAME
        # =========================

        dataset_name = st.text_input(
            "Dataset Name",
            value=uploaded_file.name
        )

        # =========================
        # SAVE DATASET
        # =========================

        if st.button(
            "Save Dataset",
            use_container_width=True
        ):

            dataset_id = save_dataset(
                df=df,
                company_id=st.session_state["company_id"],
                user_id=st.session_state["user_id"],
                dataset_name=dataset_name,
                file_name=uploaded_file.name
            )

            st.success(
                f"Dataset saved successfully! Dataset ID: {dataset_id}"
            )

            st.session_state["dataset_id"] = dataset_id

    except Exception as e:

        st.error(
            f"Error reading file: {e}"
        )