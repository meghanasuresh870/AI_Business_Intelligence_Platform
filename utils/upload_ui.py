import streamlit as st
import pandas as pd
import io

from utils.dataset_manager import save_dataset


# =========================================================
# DATASET UPLOAD
# =========================================================

def show_dataset_upload():
    """
    Allow the currently logged-in user to upload and save
    CSV or Excel datasets.

    Dataset ownership is based on user_id.
    Company ID is not required.
    """

    st.subheader("📂 Upload Business Dataset")

    # =====================================================
    # CHECK LOGIN
    # =====================================================

    user_id = st.session_state.get("user_id")

    if user_id is None:
        st.warning(
            "⚠️ Please login before uploading a dataset."
        )
        return

    # =====================================================
    # FILE UPLOAD
    # =====================================================

    uploaded_file = st.file_uploader(
        "Upload CSV or Excel file",
        type=["csv", "xlsx"],
        help="Upload your own CSV or Excel business dataset.",
    )

    if uploaded_file is None:
        return

    try:

        # =================================================
        # READ CSV
        # =================================================

        if uploaded_file.name.lower().endswith(".csv"):

            file_bytes = uploaded_file.getvalue()

            try:
                file_text = file_bytes.decode("utf-8")

            except UnicodeDecodeError:
                file_text = file_bytes.decode("latin1")

            df = pd.read_csv(
                io.StringIO(file_text)
            )

        # =================================================
        # READ EXCEL
        # =================================================

        else:

            df = pd.read_excel(
                uploaded_file
            )

        # =================================================
        # BASIC VALIDATION
        # =================================================

        if df is None or df.empty:

            st.error(
                "❌ The uploaded file is empty."
            )

            return

        # =================================================
        # FILE INFORMATION
        # =================================================

        st.success(
            f"✅ File loaded successfully: "
            f"{uploaded_file.name}"
        )

        st.write(
            f"**Rows:** {len(df):,}"
        )

        st.write(
            f"**Columns:** {len(df.columns):,}"
        )

        # =================================================
        # DATA PREVIEW
        # =================================================

        st.subheader(
            "📋 Data Preview"
        )

        st.dataframe(
            df.head(10),
            use_container_width=True
        )

        # =================================================
        # DATASET NAME
        # =================================================

        dataset_name = st.text_input(
            "Dataset Name",
            value=uploaded_file.name,
            key="dataset_name_input",
        )

        # =================================================
        # SAVE DATASET
        # =================================================

        if st.button(
            "💾 Save Dataset",
            use_container_width=True,
        ):

            if not dataset_name.strip():

                st.warning(
                    "⚠️ Please enter a dataset name."
                )

                return

            try:

                # =========================================
                # SAVE USING USER ID ONLY
                # =========================================

                dataset_id = save_dataset(
                    df=df,
                    user_id=user_id,
                    dataset_name=dataset_name.strip(),
                    file_name=uploaded_file.name,
                )

                # =========================================
                # SUCCESS
                # =========================================

                st.success(
                    "✅ Dataset saved successfully!"
                )

                st.info(
                    f"Dataset ID: {dataset_id}"
                )

                # =========================================
                # SAVE DATASET ID IN SESSION
                # =========================================

                st.session_state[
                    "dataset_id"
                ] = dataset_id

                # =========================================
                # REFRESH APPLICATION
                # =========================================

                st.rerun()

            except ValueError as e:

                st.warning(
                    f"⚠️ {e}"
                )

            except Exception as e:

                st.error(
                    f"❌ Dataset could not be saved: {e}"
                )

    except Exception as e:

        st.error(
            f"❌ Error reading file: {e}"
        )