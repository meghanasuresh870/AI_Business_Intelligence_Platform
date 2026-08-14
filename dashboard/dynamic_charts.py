import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd


# =========================================================
# NORMALIZE COLUMN NAME
# =========================================================

def _normalize_column_name(column):

    column = (
        str(column)
        .strip()
        .lower()
        .replace("_", " ")
        .replace("-", " ")
    )

    return " ".join(column.split())


# =========================================================
# GET BUSINESS NUMERIC COLUMNS
# =========================================================

def _get_business_numeric_columns(numeric_columns):

    excluded_columns = {
        "row id",
        "postal code",
        "year",
        "month",
        "quarter",
        "day",
        "week",
        "week number",
        "shipping days",
        "index",
        "id"
    }

    business_columns = []

    for column in numeric_columns:

        normalized = _normalize_column_name(column)

        if normalized not in excluded_columns:

            business_columns.append(column)

    return business_columns


# =========================================================
# GET BUSINESS CATEGORICAL COLUMNS
# =========================================================

def _get_business_categorical_columns(
    df,
    categorical_columns
):

    excluded_columns = {
        "customer id",
        "product id",
        "order id",
        "row id",
        "postal code"
    }

    business_columns = []

    for column in categorical_columns:

        normalized = _normalize_column_name(column)

        if normalized in excluded_columns:
            continue

        if column not in df.columns:
            continue

        # Avoid columns having too many unique values
        unique_count = (
            df[column]
            .dropna()
            .nunique()
        )

        if unique_count == 0:
            continue

        # Very high-cardinality text columns
        # are not useful for default business grouping
        if unique_count > 1000:
            continue

        business_columns.append(column)

    return business_columns


# =========================================================
# DYNAMIC BUSINESS ANALYSIS
# =========================================================

def show_dynamic_chart(df, columns):

    # -----------------------------------------------------
    # VALIDATE DATA
    # -----------------------------------------------------

    if df is None or df.empty:

        st.info(
            "ℹ️ No data available for business analysis."
        )

        return


    numeric_columns = columns.get(
        "numeric",
        []
    )

    categorical_columns = columns.get(
        "categorical",
        []
    )


    # -----------------------------------------------------
    # BUSINESS COLUMNS
    # -----------------------------------------------------

    business_numeric_columns = (
        _get_business_numeric_columns(
            numeric_columns
        )
    )

    business_categorical_columns = (
        _get_business_categorical_columns(
            df,
            categorical_columns
        )
    )


    # -----------------------------------------------------
    # VALIDATION
    # -----------------------------------------------------

    if not business_categorical_columns:

        st.info(
            "ℹ️ No suitable business dimensions "
            "available for analysis."
        )

        return


    if not business_numeric_columns:

        st.info(
            "ℹ️ No suitable business metrics "
            "available for analysis."
        )

        return


    # =====================================================
    # SECTION HEADER
    # =====================================================

    st.markdown(
        "### 📊 Dynamic Business Analysis"
    )

    st.caption(
        "Select any business dimension and metric "
        "to analyze the selected dataset dynamically."
    )


    # =====================================================
    # COLUMN SELECTION
    # =====================================================

    col1, col2 = st.columns(2)


    with col1:

        selected_category = st.selectbox(
            "📂 Select Business Dimension",
            business_categorical_columns,
            key="dynamic_business_dimension"
        )


    with col2:

        # Prefer Sales / Revenue if available

        preferred_metrics = [
            "sales",
            "revenue",
            "profit",
            "income",
            "amount"
        ]

        metric_options = (
            business_numeric_columns.copy()
        )

        preferred_metric = None

        for preferred in preferred_metrics:

            for column in metric_options:

                if (
                    _normalize_column_name(column)
                    == preferred
                ):

                    preferred_metric = column
                    break

            if preferred_metric:
                break


        if preferred_metric:

            metric_options.remove(
                preferred_metric
            )

            metric_options.insert(
                0,
                preferred_metric
            )


        selected_metric = st.selectbox(
            "📊 Select Business Metric",
            metric_options,
            key="dynamic_business_metric"
        )


    # =====================================================
    # PREPARE ANALYSIS DATA
    # =====================================================

    analysis_df = df[
        [
            selected_category,
            selected_metric
        ]
    ].copy()


    # Convert metric to numeric

    analysis_df[
        selected_metric
    ] = pd.to_numeric(
        analysis_df[
            selected_metric
        ],
        errors="coerce"
    )


    # Remove invalid records

    analysis_df = analysis_df.dropna(
        subset=[
            selected_category,
            selected_metric
        ]
    )


    if analysis_df.empty:

        st.warning(
            "⚠️ No valid data available for "
            "the selected dimension and metric."
        )

        return


    # =====================================================
    # GROUP DATA
    # =====================================================

    chart_data = (
        analysis_df
        .groupby(
            selected_category,
            dropna=False
        )[
            selected_metric
        ]
        .sum()
        .sort_values(
            ascending=False
        )
        .head(10)
    )


    if chart_data.empty:

        st.info(
            "ℹ️ No grouped business data available."
        )

        return


    # =====================================================
    # TOP CATEGORY
    # =====================================================

    top_category = str(
        chart_data.index[0]
    )

    top_value = float(
        chart_data.iloc[0]
    )


    # =====================================================
    # KPI CARDS
    # =====================================================

    kpi1, kpi2 = st.columns(2)


    with kpi1:

        st.metric(
            "🏆 Top "
            + selected_category,
            top_category
        )


    with kpi2:

        st.metric(
            "📊 Highest "
            + selected_metric,
            f"{top_value:,.2f}"
        )


    # =====================================================
    # CHART
    # =====================================================

    plot_data = (
        chart_data
        .sort_values(
            ascending=True
        )
    )


    fig, ax = plt.subplots(
        figsize=(6, 3.2)
    )


    ax.barh(
        plot_data.index.astype(str),
        plot_data.values
    )


    ax.set_title(
        f"{selected_metric} by "
        f"{selected_category}",
        fontsize=11,
        fontweight="bold"
    )


    ax.set_xlabel(
        selected_metric,
        fontsize=9
    )


    ax.set_ylabel(
        "",
        fontsize=9
    )


    ax.tick_params(
        axis="both",
        labelsize=8
    )


    ax.grid(
        axis="x",
        alpha=0.15
    )


    for spine in ax.spines.values():

        spine.set_visible(False)


    plt.tight_layout()


    st.pyplot(
        fig,
        use_container_width=True
    )


    plt.close(fig)


    # =====================================================
    # ANALYSIS SUMMARY
    # =====================================================

    st.info(
        f"📌 **{top_category}** has the highest "
        f"total **{selected_metric}** with "
        f"**{top_value:,.2f}**."
    )


    # =====================================================
    # ANALYSIS TABLE
    # =====================================================

    with st.expander(
        "📋 View Analysis Data"
    ):

        display_data = (
            chart_data
            .reset_index()
        )


        display_data.columns = [
            selected_category,
            f"Total {selected_metric}"
        ]


        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )