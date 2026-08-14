import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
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

    return " ".join(
        column.split()
    )


# =========================================================
# FIND COLUMN
# =========================================================

def _find_column(df, possible_names):

    normalized_columns = {
        _normalize_column_name(column): column
        for column in df.columns
    }

    for name in possible_names:

        normalized_name = (
            _normalize_column_name(name)
        )

        if normalized_name in normalized_columns:

            return normalized_columns[
                normalized_name
            ]

    return None


# =========================================================
# FIND BUSINESS NUMERIC COLUMNS
# =========================================================

def _get_business_numeric_columns(df):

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
        "customer id",
        "order id",
        "product id"
    }

    numeric_columns = (
        df.select_dtypes(
            include="number"
        ).columns.tolist()
    )

    business_columns = []

    for column in numeric_columns:

        normalized = _normalize_column_name(
            column
        )

        if normalized not in excluded_columns:

            business_columns.append(
                column
            )

    return business_columns


# =========================================================
# DYNAMIC BUSINESS ANALYSIS
# =========================================================

def show_dynamic_chart(df, columns):

    if df is None or df.empty:

        return


    numeric_columns = columns.get(
        "numeric",
        []
    )

    categorical_columns = columns.get(
        "categorical",
        []
    )


    # =====================================================
    # REMOVE TECHNICAL COLUMNS
    # =====================================================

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
        "customer id",
        "order id",
        "product id"
    }

    business_numeric_columns = []

    for column in numeric_columns:

        normalized = _normalize_column_name(
            column
        )

        if normalized not in excluded_columns:

            business_numeric_columns.append(
                column
            )


    # =====================================================
    # VALIDATION
    # =====================================================

    if not categorical_columns:

        st.info(
            "ℹ️ No categorical columns available "
            "for business analysis."
        )

        return


    if not business_numeric_columns:

        st.info(
            "ℹ️ No suitable numeric business "
            "metrics available."
        )

        return


    # =====================================================
    # SECTION
    # =====================================================

    st.markdown(
        "### 📊 Dynamic Business Analysis"
    )

    st.caption(
        "Select a business dimension and metric "
        "to analyze your dataset dynamically."
    )


    # =====================================================
    # SELECTION
    # =====================================================

    col1, col2 = st.columns(2)

    with col1:

        category = st.selectbox(
            "📂 Select Category",
            categorical_columns,
            key="dynamic_category"
        )

    with col2:

        metric = st.selectbox(
            "📊 Select Metric",
            business_numeric_columns,
            key="dynamic_metric"
        )


    # =====================================================
    # PREPARE DATA
    # =====================================================

    analysis_df = df[
        [
            category,
            metric
        ]
    ].copy()

    analysis_df[metric] = pd.to_numeric(
        analysis_df[metric],
        errors="coerce"
    )

    analysis_df = analysis_df.dropna(
        subset=[
            category,
            metric
        ]
    )


    if analysis_df.empty:

        st.warning(
            "⚠️ No valid data available for "
            "the selected columns."
        )

        return


    # =====================================================
    # GROUP DATA
    # =====================================================

    chart_data = (
        analysis_df
        .groupby(category)[metric]
        .sum()
        .sort_values(
            ascending=False
        )
        .head(8)
    )


    if chart_data.empty:

        st.info(
            "ℹ️ No grouped business data available."
        )

        return


    # =====================================================
    # KPI SUMMARY
    # =====================================================

    highest_category = chart_data.index[0]

    highest_value = chart_data.iloc[0]


    kpi1, kpi2 = st.columns(2)

    with kpi1:

        st.metric(
            "🏆 Top Category",
            str(highest_category)
        )

    with kpi2:

        st.metric(
            f"📊 Highest {metric}",
            f"{highest_value:,.2f}"
        )


    # =====================================================
    # CHART
    # =====================================================

    fig, ax = plt.subplots(
        figsize=(7, 3.5)
    )

    chart_data.sort_values().plot(
        kind="barh",
        ax=ax
    )

    ax.set_title(
        f"{metric} by {category}",
        fontsize=11,
        fontweight="bold"
    )

    ax.set_xlabel(
        metric,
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
    # ANALYSIS DATA
    # =====================================================

    with st.expander(
        "📋 View Analysis Data"
    ):

        display_data = (
            chart_data
            .reset_index()
        )

        display_data.columns = [
            category,
            f"Total {metric}"
        ]

        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )


# =========================================================
# SALES BY CATEGORY
# =========================================================

def sales_by_category(df):

    category_column = _find_column(
        df,
        [
            "Category",
            "Product Category",
            "Product Type",
            "Category Name"
        ]
    )

    sales_column = _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Revenue",
            "Total Sales",
            "Total Revenue"
        ]
    )

    if (
        not category_column
        or not sales_column
    ):

        return


    data = df[
        [
            category_column,
            sales_column
        ]
    ].copy()

    data[sales_column] = pd.to_numeric(
        data[sales_column],
        errors="coerce"
    )

    data = data.dropna()


    if data.empty:

        return


    category_sales = (
        data
        .groupby(category_column)[sales_column]
        .sum()
        .sort_values()
    )


    fig, ax = plt.subplots(
        figsize=(8, 4)
    )

    ax.bar(
        category_sales.index.astype(str),
        category_sales.values
    )

    ax.set_title(
        "Sales by Category",
        fontsize=11,
        fontweight="bold"
    )

    ax.set_xlabel(
        ""
    )

    ax.set_ylabel(
        "Sales"
    )

    ax.tick_params(
        labelsize=8
    )

    ax.grid(
        axis="y",
        alpha=0.15
    )

    plt.xticks(
        rotation=0
    )

    plt.tight_layout()

    st.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)


# =========================================================
# PROFIT BY CATEGORY
# =========================================================

def profit_by_category(df):

    category_column = _find_column(
        df,
        [
            "Category",
            "Product Category",
            "Product Type",
            "Category Name"
        ]
    )

    profit_column = _find_column(
        df,
        [
            "Profit",
            "Net Profit",
            "Gross Profit",
            "Net Income"
        ]
    )

    if (
        not category_column
        or not profit_column
    ):

        return


    data = df[
        [
            category_column,
            profit_column
        ]
    ].copy()

    data[profit_column] = pd.to_numeric(
        data[profit_column],
        errors="coerce"
    )

    data = data.dropna()


    if data.empty:

        return


    category_profit = (
        data
        .groupby(category_column)[profit_column]
        .sum()
        .sort_values()
    )


    fig, ax = plt.subplots(
        figsize=(8, 4)
    )

    ax.bar(
        category_profit.index.astype(str),
        category_profit.values
    )

    ax.set_title(
        "Profit by Category",
        fontsize=11,
        fontweight="bold"
    )

    ax.set_xlabel(
        ""
    )

    ax.set_ylabel(
        "Profit"
    )

    ax.tick_params(
        labelsize=8
    )

    ax.grid(
        axis="y",
        alpha=0.15
    )

    plt.tight_layout()

    st.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)


# =========================================================
# SALES BY REGION
# =========================================================

def sales_by_region(df):

    region_column = _find_column(
        df,
        [
            "Region",
            "Area",
            "Territory",
            "Zone",
            "Location"
        ]
    )

    sales_column = _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Revenue",
            "Total Sales",
            "Total Revenue"
        ]
    )

    if (
        not region_column
        or not sales_column
    ):

        return


    data = df[
        [
            region_column,
            sales_column
        ]
    ].copy()

    data[sales_column] = pd.to_numeric(
        data[sales_column],
        errors="coerce"
    )

    data = data.dropna()


    if data.empty:

        return


    region_sales = (
        data
        .groupby(region_column)[sales_column]
        .sum()
        .sort_values()
    )


    fig, ax = plt.subplots(
        figsize=(8, 4)
    )

    ax.bar(
        region_sales.index.astype(str),
        region_sales.values
    )

    ax.set_title(
        "Sales by Region",
        fontsize=11,
        fontweight="bold"
    )

    ax.set_xlabel(
        ""
    )

    ax.set_ylabel(
        "Sales"
    )

    ax.tick_params(
        labelsize=8
    )

    ax.grid(
        axis="y",
        alpha=0.15
    )

    plt.tight_layout()

    st.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)


# =========================================================
# MONTHLY SALES TREND
# =========================================================

def monthly_sales_trend(df):

    date_column = _find_column(
        df,
        [
            "Order Date",
            "Sale Date",
            "Sales Date",
            "Transaction Date",
            "Invoice Date",
            "Purchase Date",
            "Created Date",
            "Date"
        ]
    )

    sales_column = _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Revenue",
            "Total Sales",
            "Total Revenue"
        ]
    )

    if (
        not date_column
        or not sales_column
    ):

        return


    data = df[
        [
            date_column,
            sales_column
        ]
    ].copy()

    data[date_column] = pd.to_datetime(
        data[date_column],
        errors="coerce"
    )

    data[sales_column] = pd.to_numeric(
        data[sales_column],
        errors="coerce"
    )

    data = data.dropna()


    if data.empty:

        return


    monthly_sales = (
        data
        .groupby(
            data[date_column].dt.to_period("M")
        )[sales_column]
        .sum()
    )


    if monthly_sales.empty:

        return


    fig, ax = plt.subplots(
        figsize=(10, 4)
    )

    ax.plot(
        monthly_sales.index.astype(str),
        monthly_sales.values,
        marker="o"
    )

    ax.set_title(
        "Monthly Sales Trend",
        fontsize=11,
        fontweight="bold"
    )

    ax.set_xlabel(
        "Month"
    )

    ax.set_ylabel(
        "Sales"
    )

    ax.tick_params(
        axis="x",
        labelsize=7,
        rotation=45
    )

    ax.tick_params(
        axis="y",
        labelsize=8
    )

    ax.grid(
        True,
        alpha=0.2
    )

    plt.tight_layout()

    st.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)


# =========================================================
# TOP PRODUCTS
# =========================================================

def top_products(df):

    product_column = _find_column(
        df,
        [
            "Product Name",
            "Product",
            "Item",
            "Item Name",
            "Product Description"
        ]
    )

    sales_column = _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Revenue",
            "Total Sales",
            "Total Revenue"
        ]
    )

    if (
        not product_column
        or not sales_column
    ):

        return


    data = df[
        [
            product_column,
            sales_column
        ]
    ].copy()

    data[sales_column] = pd.to_numeric(
        data[sales_column],
        errors="coerce"
    )

    data = data.dropna()


    if data.empty:

        return


    top = (
        data
        .groupby(product_column)[sales_column]
        .sum()
        .sort_values(
            ascending=False
        )
        .head(10)
        .sort_values()
    )


    fig, ax = plt.subplots(
        figsize=(10, 5)
    )

    ax.barh(
        top.index.astype(str),
        top.values
    )

    ax.set_title(
        "Top 10 Products by Sales",
        fontsize=11,
        fontweight="bold"
    )

    ax.set_xlabel(
        "Sales"
    )

    ax.set_ylabel(
        ""
    )

    ax.tick_params(
        labelsize=7
    )

    ax.grid(
        axis="x",
        alpha=0.15
    )

    plt.tight_layout()

    st.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)


# =========================================================
# CORRELATION HEATMAP
# =========================================================

def correlation_heatmap(df):

    numeric_data = (
        df.select_dtypes(
            include="number"
        )
    )


    # Remove technical/helper columns

    excluded_columns = []

    for column in numeric_data.columns:

        normalized = _normalize_column_name(
            column
        )

        if normalized in {
            "row id",
            "postal code",
            "year",
            "month",
            "quarter",
            "day",
            "week",
            "week number",
            "shipping days"
        }:

            excluded_columns.append(
                column
            )


    numeric_data = numeric_data.drop(
        columns=excluded_columns,
        errors="ignore"
    )


    if numeric_data.shape[1] < 2:

        return


    correlation = (
        numeric_data.corr()
    )


    fig, ax = plt.subplots(
        figsize=(8, 6)
    )

    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="Blues",
        ax=ax
    )

    ax.set_title(
        "Business Metrics Correlation",
        fontsize=11,
        fontweight="bold"
    )

    plt.tight_layout()

    st.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)