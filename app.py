import streamlit as st
import pandas as pd


# =========================================================
# UTILITIES
# =========================================================

from utils.dynamic_kpi import calculate_dynamic_kpis
from utils.data_cleaner import clean_data
from utils.feature_engineering import create_features
from utils.column_mapping import detect_business_columns
from utils.column_detector import detect_columns
from utils.dataset_profile import get_dataset_profile
from utils.data_validator import validate_dataset
from utils.database_loader import get_user_datasets


# =========================================================
# DATABASE / DATASET
# =========================================================

from utils.dataset_selector import show_dataset_selector
from utils.upload_ui import show_dataset_upload


# =========================================================
# AI / ANALYTICS
# =========================================================

from utils.ai_insights import generate_insights
from utils.business_qa import answer_business_question
from utils.decision_engine import generate_decision_support


# =========================================================
# MODELS
# =========================================================

from models.sales_forecasting import forecast_sales
from models.dynamic_anomaly import detect_dynamic_anomalies


# =========================================================
# UI
# =========================================================

from dashboard.dashboard import show_header

from dashboard.charts import (
    sales_by_category_chart,
    sales_by_region_chart,
    monthly_sales_chart,
    profit_by_category_chart,
    top_products_chart
)

from dashboard.dynamic_charts import show_dynamic_chart

from utils.auth_ui import (
    show_login,
    show_signup,
    logout
)
st.markdown(
    "<h1 style='text-align: center;'>📊 AI Business Intelligence Platform</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align: center;'>"
    "Smart Business Analytics • AI Insights • Decision Support • Forecasting"
    "</p>",
    unsafe_allow_html=True
)
# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="AI Business Intelligence Platform",
    page_icon="🤖",
    layout="wide"
)
# =========================================================
# PLATFORM HEADER
# =========================================================

#st.markdown(
    #"""
 #   # 📊 AI Business Intelligence Platform

  #  ### 🚀 Smart Business Analytics Dashboard

   # Analyze business performance, generate AI insights,
    #predict future sales and support better business decisions.
    #"""
#)

#st.markdown("---")

# =========================================================
# SESSION STATE
# =========================================================

if "logged_in" not in st.session_state:

    st.session_state["logged_in"] = False


# =========================================================
# LOGIN / SIGNUP
# =========================================================

if not st.session_state["logged_in"]:

    login_tab, signup_tab = st.tabs(
        ["🔐 Login", "📝 Signup"]
    )

    with login_tab:

        show_login()

    with signup_tab:

        show_signup()

    st.stop()


# =========================================================
# USER INFORMATION
# =========================================================

st.sidebar.success(
    f"Welcome, {st.session_state['full_name']}"
)

st.sidebar.write(
    f"Role: {st.session_state['role']}"
)

st.sidebar.write(
    f"Company ID: {st.session_state['user_id']}"
)


if st.sidebar.button("Logout"):

    logout()

    st.stop()


# =========================================================
# INITIALIZE FORECAST VARIABLES
# IMPORTANT:
# Q&A SECTION uses these variables later
# =========================================================

selected_dynamic_forecast = None
forecast_historical_data = None

# =========================================================
# USER PROFILE
# =========================================================

st.markdown("---")

st.header("👤 User Profile")

user_type = st.selectbox(
    "Select User Type",
    [
        "Student",
        "Data Analyst",
        "Business User",
        "Professional",
        "Other"
    ],
    key="user_type"
)

st.caption(
    "You can upload and analyze your own CSV or Excel dataset."
)


# =========================================================
# DATASET SELECTION
# =========================================================

st.markdown("---")

st.header("📊 Dataset Selection")

df = show_dataset_selector(
    st.session_state["user_id"]
)


# =========================================================
# NO DATASET HANDLING
# =========================================================

if df is None or df.empty:

    st.info(
        "📂 No dataset available yet."
    )

    st.markdown(
        """
        ### 🚀 Get Started

        Upload your own **CSV or Excel dataset** below.

        You do not need to be part of a company to use this platform.
        Students, analysts, professionals, and business users can
        upload and analyze their own datasets.
        """
    )

    st.markdown("---")

    st.header("📂 Upload Your Dataset")

    show_dataset_upload()

    # IMPORTANT:
    # Stop execution here.
    # Do not run len(df), df.shape, validation,
    # cleaning, feature engineering, KPIs, charts, etc.

    st.stop()


# =========================================================
# SELECTED DATASET INFORMATION
# =========================================================

st.write(
    "### 🧪 Selected Dataset"
)

st.write(
    "Rows:",
    len(df)
)

st.write(
    "Columns:",
    df.shape[1]
)

st.write(
    "Column Names:",
    list(df.columns)
)


# =========================================================
# DATASET VALIDATION
# =========================================================

validation = validate_dataset(df)

if not validation["valid"]:

    st.error(
        "❌ Dataset validation failed."
    )

    for error in validation.get(
        "errors",
        []
    ):
        st.error(error)

    for warning in validation.get(
        "warnings",
        []
    ):
        st.warning(warning)

    st.stop()


# =========================================================
# VALIDATION WARNINGS
# =========================================================

for warning in validation.get(
    "warnings",
    []
):
    st.warning(warning)

st.success(
    "✅ Dataset validation successful."
)


# =========================================================
# DATASET MANAGEMENT
# =========================================================

st.markdown("---")

st.header(
    "📂 Upload Another Dataset"
)

show_dataset_upload()


# =========================================================
# CLEAN DATA
# =========================================================

try:

    df = clean_data(df)

except Exception as e:

    st.error(
        f"❌ Data cleaning failed: {e}"
    )

    st.stop()


# =========================================================
# FEATURE ENGINEERING
# =========================================================

try:

    df = create_features(df)

except Exception as e:

    st.warning(
        f"⚠️ Feature engineering skipped: {e}"
    )

# =========================================================
# BUSINESS COLUMN DETECTION
# =========================================================

business_columns = detect_business_columns(
    df
)


# =========================================================
# NORMALIZE IMPORTANT BUSINESS COLUMNS
# =========================================================

rename_map = {}


# ---------------------------------------------------------
# DATE
# ---------------------------------------------------------

date_column = business_columns.get(
    "date"
)


if (
    date_column
    and date_column in df.columns
    and date_column != "Order Date"
):

    rename_map[
        date_column
    ] = "Order Date"


# ---------------------------------------------------------
# SALES
# ---------------------------------------------------------

sales_column = business_columns.get(
    "sales"
)


if (
    sales_column
    and sales_column in df.columns
    and sales_column != "Sales"
):

    rename_map[
        sales_column
    ] = "Sales"


# ---------------------------------------------------------
# PROFIT
# ---------------------------------------------------------

profit_column = business_columns.get(
    "profit"
)


if (
    profit_column
    and profit_column in df.columns
    and profit_column != "Profit"
):

    rename_map[
        profit_column
    ] = "Profit"


# ---------------------------------------------------------
# CATEGORY
# ---------------------------------------------------------

category_column = business_columns.get(
    "category"
)


if (
    category_column
    and category_column in df.columns
    and category_column != "Category"
):

    rename_map[
        category_column
    ] = "Category"


# ---------------------------------------------------------
# REGION
# ---------------------------------------------------------

region_column = business_columns.get(
    "region"
)


if (
    region_column
    and region_column in df.columns
    and region_column != "Region"
):

    rename_map[
        region_column
    ] = "Region"


# ---------------------------------------------------------
# CUSTOMER
# ---------------------------------------------------------

customer_column = business_columns.get(
    "customer"
)


if (
    customer_column
    and customer_column in df.columns
    and customer_column != "Customer ID"
):

    rename_map[
        customer_column
    ] = "Customer ID"


# =========================================================
# APPLY NORMALIZATION
# =========================================================

if rename_map:

    df = df.rename(
        columns=rename_map
    )


# =========================================================
# RE-DETECT COLUMNS
# =========================================================

detected_columns = detect_columns(
    df
)

business_columns = detect_business_columns(
    df
)


# =========================================================
# DATA STRUCTURE
# =========================================================

st.markdown("---")

st.header(
    "🔍 Data Structure"
)

st.write(
    "📅 Date Columns:",
    detected_columns.get(
        "date",
        []
    )
)

st.write(
    "🔢 Numeric Columns:",
    detected_columns.get(
        "numeric",
        []
    )
)

st.write(
    "🔤 Categorical Columns:",
    detected_columns.get(
        "categorical",
        []
    )
)


# =========================================================
# DATASET PROFILE
# =========================================================

profile = get_dataset_profile(
    df
)

st.markdown("---")

st.markdown(
    "### 📊 Dataset Profile"
)


# =========================================================
# MAIN KPI CARDS
# =========================================================

col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "Rows",
        f"{profile['rows']:,}"
    )


with col2:

    st.metric(
        "Columns",
        f"{profile['columns']:,}"
    )


with col3:

    st.metric(
        "Missing Values",
        f"{profile['missing_values']:,}"
    )


with col4:

    st.metric(
        "Duplicate Rows",
        f"{profile['duplicate_rows']:,}"
    )


# =========================================================
# COLUMN TYPE SUMMARY
# =========================================================

col5, col6, col7 = st.columns(3)


with col5:

    st.metric(
        "Numeric Columns",
        f"{profile['numeric_columns']:,}"
    )


with col6:

    st.metric(
        "Categorical Columns",
        f"{profile['categorical_columns']:,}"
    )


with col7:

    st.metric(
        "Date Columns",
        f"{profile['date_columns']:,}"
    )


# =========================================================
# DATASET DETAILS
# =========================================================

with st.expander(
    "🔎 View Dataset Details"
):

    detail_col1, detail_col2 = st.columns(2)


    with detail_col1:

        st.write(
            f"**Total Rows:** "
            f"{profile['rows']:,}"
        )

        st.write(
            f"**Total Columns:** "
            f"{profile['columns']:,}"
        )

        st.write(
            f"**Missing Values:** "
            f"{profile['missing_values']:,}"
        )


    with detail_col2:

        st.write(
            f"**Duplicate Rows:** "
            f"{profile['duplicate_rows']:,}"
        )

        st.write(
            f"**Numeric Columns:** "
            f"{profile['numeric_columns']:,}"
        )

        st.write(
            f"**Categorical Columns:** "
            f"{profile['categorical_columns']:,}"
        )


    st.write(
        f"**Date Columns:** "
        f"{profile['date_columns']:,}"
    )


# =========================================================
# SIDEBAR FILTERS
# =========================================================

st.sidebar.markdown("---")

st.sidebar.header(
    "🎛️ Dashboard Filters"
)

filter_columns = []


# =========================================================
# YEAR FILTER
# =========================================================

if "Year" in df.columns:

    years = sorted(
        df["Year"]
        .dropna()
        .unique()
        .tolist()
    )

    if years:

        selected_year = st.sidebar.multiselect(
            "📅 Select Year",
            years,
            default=years,
            key="filter_year"
        )

        filter_columns.append(
            (
                "Year",
                selected_year
            )
        )


# =========================================================
# CATEGORY FILTER
# =========================================================

if "Category" in df.columns:

    categories = sorted(
        df["Category"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    if categories:

        selected_category = st.sidebar.multiselect(
            "📦 Select Category",
            categories,
            default=categories,
            key="filter_category"
        )

        filter_columns.append(
            (
                "Category",
                selected_category
            )
        )


# =========================================================
# REGION FILTER
# =========================================================

if "Region" in df.columns:

    regions = sorted(
        df["Region"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    if regions:

        selected_region = st.sidebar.multiselect(
            "🌍 Select Region",
            regions,
            default=regions,
            key="filter_region"
        )

        filter_columns.append(
            (
                "Region",
                selected_region
            )
        )


# =========================================================
# GENDER FILTER
# =========================================================

gender_column = None


for column in df.columns:

    if str(column).strip().lower() == "gender":

        gender_column = column

        break


if gender_column:

    genders = sorted(
        df[gender_column]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    if genders:

        selected_gender = st.sidebar.multiselect(
            "👤 Select Gender",
            genders,
            default=genders,
            key="filter_gender"
        )

        filter_columns.append(
            (
                gender_column,
                selected_gender
            )
        )


# =========================================================
# APPLY FILTERS
# =========================================================

filtered_df = df.copy()


for column, selected_values in filter_columns:

    if (
        column in filtered_df.columns
        and selected_values
    ):

        filtered_df = filtered_df[
            filtered_df[column].isin(
                selected_values
            )
        ].copy()


# =========================================================
# EMPTY FILTER RESULT
# =========================================================

if filtered_df.empty:

    st.warning(
        "⚠️ No records match the selected filters."
    )

    st.stop()


# =========================================================
# DATE ANALYSIS
# =========================================================

date_column = business_columns.get(
    "date"
)


if (
    date_column
    and date_column in filtered_df.columns
):

    st.markdown("---")

    st.header(
        "📅 Date Analysis"
    )

    date_data = filtered_df.copy()

    date_data[date_column] = pd.to_datetime(
        date_data[date_column],
        errors="coerce"
    )

    date_data = date_data.dropna(
        subset=[date_column]
    )


    if not date_data.empty:

        available_years = sorted(
            date_data[
                date_column
            ]
            .dt.year
            .dropna()
            .unique()
        )

        st.write(
            "📅 Available Years:",
            available_years
        )


    else:

        st.info(
            "ℹ️ No valid date values available."
        )


else:

    st.info(
        "ℹ️ No date column available "
        "for date analysis."
    )


# =========================================================
# DYNAMIC DATASET KPIs
# =========================================================

dynamic_kpis = calculate_dynamic_kpis(
    filtered_df
)


st.markdown("---")

st.header(
    "📊 Dynamic Dataset KPIs"
)


col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "Rows",
        dynamic_kpis.get(
            "Rows",
            len(filtered_df)
        )
    )


with col2:

    st.metric(
        "Columns",
        dynamic_kpis.get(
            "Columns",
            filtered_df.shape[1]
        )
    )


with col3:

    total_sales = dynamic_kpis.get(
        "Total Sales"
    )

    st.metric(
        "💰 Total Sales",
        (
            f"${total_sales:,.2f}"
            if total_sales is not None
            else "N/A"
        )
    )


with col4:

    total_profit = dynamic_kpis.get(
        "Total Profit"
    )

    st.metric(
        "📈 Total Profit",
        (
            f"${total_profit:,.2f}"
            if total_profit is not None
            else "N/A"
        )
    )


# =========================================================
# ADDITIONAL KPIs
# =========================================================

additional_kpis = []


if "Total Quantity" in dynamic_kpis:

    additional_kpis.append(
        (
            "📦 Total Quantity",
            dynamic_kpis[
                "Total Quantity"
            ]
        )
    )


if "Customers" in dynamic_kpis:

    additional_kpis.append(
        (
            "👥 Customers",
            dynamic_kpis[
                "Customers"
            ]
        )
    )


if "Orders" in dynamic_kpis:

    additional_kpis.append(
        (
            "🧾 Orders",
            dynamic_kpis[
                "Orders"
            ]
        )
    )


if additional_kpis:

    st.markdown(
        "### 📊 Additional Business KPIs"
    )

    cols = st.columns(
        min(
            len(additional_kpis),
            4
        )
    )


    for index, (label, value) in enumerate(
        additional_kpis
    ):

        with cols[index]:

            st.metric(
                label,
                f"{value:,.0f}"
            )


# =========================================================
# HEADER
# =========================================================

show_header()


# =========================================================
# STANDARD BUSINESS CHARTS
# =========================================================

st.markdown("---")

chart_col1, chart_col2 = st.columns(2)


with chart_col1:

    # -----------------------------------------------------
    # Sales by Category
    # -----------------------------------------------------

    if (
        business_columns.get("category")
        and business_columns.get("sales")
        and "Category" in filtered_df.columns
        and "Sales" in filtered_df.columns
    ):

        try:

            sales_by_category_chart(
                filtered_df
            )

        except Exception as e:

            st.warning(
                f"⚠️ Category chart unavailable: {e}"
            )


    # -----------------------------------------------------
    # Monthly Sales
    # -----------------------------------------------------

    if (
        date_column
        and "Sales" in filtered_df.columns
    ):

        try:

            monthly_sales_chart(
                filtered_df
            )

        except Exception as e:

            st.warning(
                f"⚠️ Monthly sales chart unavailable: {e}"
            )


with chart_col2:

    # -----------------------------------------------------
    # Sales by Region
    # -----------------------------------------------------

    if (
        business_columns.get("region")
        and business_columns.get("sales")
        and "Region" in filtered_df.columns
        and "Sales" in filtered_df.columns
    ):

        try:

            sales_by_region_chart(
                filtered_df
            )

        except Exception as e:

            st.warning(
                f"⚠️ Region chart unavailable: {e}"
            )


    # -----------------------------------------------------
    # Profit by Category
    # -----------------------------------------------------

    if (
        business_columns.get("category")
        and business_columns.get("profit")
        and "Category" in filtered_df.columns
        and "Profit" in filtered_df.columns
    ):

        try:

            profit_by_category_chart(
                filtered_df
            )

        except Exception as e:

            st.warning(
                f"⚠️ Profit chart unavailable: {e}"
            )


# =========================================================
# TOP PRODUCTS
# =========================================================

if (
    "Product Name" in filtered_df.columns
    and "Sales" in filtered_df.columns
):

    st.markdown("---")

    try:

        top_products_chart(
            filtered_df
        )

    except Exception as e:

        st.warning(
            f"⚠️ Product chart unavailable: {e}"
        )


# =========================================================
# AUTOMATIC BUSINESS ANALYSIS
# =========================================================

st.markdown("---")

show_dynamic_chart(
    filtered_df,
    detected_columns
)


# =========================================================
# AI BUSINESS INSIGHTS
# =========================================================

st.markdown("---")

st.markdown(
    "## 🤖 AI Business Insights"
)


try:

    insights = generate_insights(
        filtered_df
    )


    if insights:

        for insight in insights:

            st.info(
                insight
            )


    else:

        st.info(
            "ℹ️ No business insights available "
            "for this dataset."
        )


except Exception as e:

    st.warning(
        f"⚠️ AI insights unavailable: {e}"
    )


# =========================================================
# DYNAMIC ANOMALY DETECTION
# =========================================================

dynamic_anomalies = None


st.markdown("---")

st.header(
    "🚨 Dynamic Anomaly Detection"
)


date_columns = detected_columns.get(
    "date",
    []
)

numeric_columns = detected_columns.get(
    "numeric",
    []
)


# =========================================================
# REMOVE TECHNICAL / HELPER COLUMNS
# =========================================================

excluded_anomaly_columns = {

    "year",
    "month",
    "day",
    "quarter",
    "week",
    "week number",
    "week_number",

    "row id",
    "row_id",

    "postal code",
    "postal_code",

    "shipping days",
    "shipping_days"
}


anomaly_metrics = []


for column in numeric_columns:

    normalized_column = (
        str(column)
        .strip()
        .lower()
        .replace("_", " ")
        .replace("-", " ")
    )

    normalized_column = (
        " ".join(
            normalized_column.split()
        )
    )


    if normalized_column not in (
        excluded_anomaly_columns
    ):

        anomaly_metrics.append(
            column
        )


# =========================================================
# CHECK AVAILABILITY
# =========================================================

if (
    date_columns
    and anomaly_metrics
):

    col1, col2 = st.columns(2)


    with col1:

        anomaly_date = st.selectbox(
            "📅 Select Date Column",
            date_columns,
            key="anomaly_date"
        )


    with col2:

        anomaly_metric = st.selectbox(
            "📊 Select Metric",
            anomaly_metrics,
            key="anomaly_metric"
        )


    try:

        monthly_data, dynamic_anomalies = (
            detect_dynamic_anomalies(
                filtered_df,
                anomaly_date,
                anomaly_metric
            )
        )


        if (
            dynamic_anomalies is None
            or dynamic_anomalies.empty
        ):

            st.success(
                "✅ No unusual month-to-month "
                "changes detected."
            )


        else:

            st.warning(
                f"🚨 {len(dynamic_anomalies)} unusual "
                f"changes detected in "
                f"'{anomaly_metric}'."
            )


            st.dataframe(
                dynamic_anomalies,
                use_container_width=True,
                hide_index=True
            )


    except ValueError as e:

        st.warning(
            f"⚠️ Anomaly detection unavailable: {e}"
        )


    except Exception as e:

        st.info(
            f"ℹ️ Unable to perform anomaly detection: {e}"
        )


else:

    st.info(
        "⚠️ Anomaly Detection requires at least "
        "one date column and one suitable numeric "
        "business metric."
    )


# =========================================================
# AI DECISION SUPPORT
# =========================================================

st.markdown("---")

st.markdown(
    "## 🧠 AI Decision Support"
)


try:

    decisions = generate_decision_support(
        filtered_df
    )


    if decisions:

        for decision in decisions:

            st.warning(
                decision
            )


    else:

        st.info(
            "ℹ️ No decision-support insights "
            "available for this dataset."
        )


except Exception as e:

    st.warning(
        f"⚠️ Decision support unavailable: {e}"
    )


# =========================================================
# DYNAMIC FORECASTING
# =========================================================

st.markdown("---")

st.header(
    "🔮 Dynamic Forecasting"
)


dynamic_date_columns = detected_columns.get(
    "date",
    []
)

dynamic_numeric_columns = detected_columns.get(
    "numeric",
    []
)


preferred_metric = business_columns.get(
    "sales"
)


# =========================================================
# FORECASTING AVAILABILITY
# =========================================================

if (
    dynamic_date_columns
    and dynamic_numeric_columns
):

    # =====================================================
    # DATE COLUMN
    # =====================================================

    selected_forecast_date = st.selectbox(
        "📅 Select Date Column",
        dynamic_date_columns,
        key="dynamic_forecast_date"
    )


    # =====================================================
    # REMOVE TECHNICAL COLUMNS
    # =====================================================

    excluded_forecast_columns = {

        "year",
        "month",
        "day",
        "quarter",

        "week",
        "week number",
        "week_number",

        "shipping days",
        "shipping_days",

        "row id",
        "row_id",

        "postal code",
        "postal_code"
    }


    forecast_metrics = []


    for column in dynamic_numeric_columns:

        normalized_column = (
            str(column)
            .strip()
            .lower()
            .replace("_", " ")
            .replace("-", " ")
        )

        normalized_column = (
            " ".join(
                normalized_column.split()
            )
        )


        if normalized_column not in (
            excluded_forecast_columns
        ):

            forecast_metrics.append(
                column
            )


    # =====================================================
    # PUT SALES FIRST
    # =====================================================

    if (
        preferred_metric
        and preferred_metric in forecast_metrics
    ):

        forecast_metrics.remove(
            preferred_metric
        )

        forecast_metrics.insert(
            0,
            preferred_metric
        )


    # =====================================================
    # CHECK VALID METRICS
    # =====================================================

    if forecast_metrics:

        selected_forecast_metric = st.selectbox(
            "💰 Select Metric",
            forecast_metrics,
            key="dynamic_forecast_metric"
        )


        try:

            # =================================================
            # GENERATE FORECAST
            # =================================================

            (
                forecast_historical_data,
                selected_dynamic_forecast
            ) = forecast_sales(

                filtered_df,

                periods=6,

                date_column=(
                    selected_forecast_date
                ),

                metric_column=(
                    selected_forecast_metric
                )
            )


            # =================================================
            # FORECAST SUMMARY
            # =================================================

            st.markdown("---")

            st.subheader(
                f"📈 {selected_forecast_metric} Forecast"
            )

            st.caption(
                "Next 6 months forecast"
            )


            # =================================================
            # FORECAST TABLE
            # =================================================

            if (
                selected_dynamic_forecast is not None
                and not selected_dynamic_forecast.empty
            ):

                st.dataframe(
                    selected_dynamic_forecast,
                    use_container_width=True,
                    hide_index=True
                )


            # =================================================
            # FORECAST TREND
            # =================================================

            if (
                forecast_historical_data is not None
                and selected_dynamic_forecast is not None
            ):

                try:

                    import plotly.graph_objects as go


                    # =========================================
                    # HISTORICAL DATA
                    # =========================================

                    historical_chart = (
                        forecast_historical_data.copy()
                    )


                    historical_chart[
                        selected_forecast_date
                    ] = pd.to_datetime(
                        historical_chart[
                            selected_forecast_date
                        ],
                        errors="coerce"
                    )


                    historical_chart[
                        selected_forecast_metric
                    ] = pd.to_numeric(
                        historical_chart[
                            selected_forecast_metric
                        ],
                        errors="coerce"
                    )


                    historical_chart = (
                        historical_chart
                        .dropna(
                            subset=[
                                selected_forecast_date,
                                selected_forecast_metric
                            ]
                        )
                    )


                    # =========================================
                    # FORECAST DATA
                    # =========================================

                    forecast_chart = (
                        selected_dynamic_forecast.copy()
                    )


                    forecast_date_column = (
                        forecast_chart.columns[0]
                    )

                    forecast_value_column = (
                        forecast_chart.columns[1]
                    )


                    forecast_chart[
                        forecast_date_column
                    ] = pd.to_datetime(
                        forecast_chart[
                            forecast_date_column
                        ],
                        errors="coerce"
                    )


                    forecast_chart[
                        forecast_value_column
                    ] = pd.to_numeric(
                        forecast_chart[
                            forecast_value_column
                        ],
                        errors="coerce"
                    )


                    forecast_chart = (
                        forecast_chart
                        .dropna(
                            subset=[
                                forecast_date_column,
                                forecast_value_column
                            ]
                        )
                    )


                    # =========================================
                    # FORECAST GRAPH
                    # =========================================

                    if (
                        not historical_chart.empty
                        and not forecast_chart.empty
                    ):

                        st.markdown(
                            "### 📊 Forecast Trend"
                        )


                        fig = go.Figure()


                        # -------------------------------------
                        # HISTORICAL
                        # -------------------------------------

                        fig.add_trace(
                            go.Scatter(
                                x=historical_chart[
                                    selected_forecast_date
                                ],

                                y=historical_chart[
                                    selected_forecast_metric
                                ],

                                mode="lines+markers",

                                name="Historical"
                            )
                        )


                        # -------------------------------------
                        # FORECAST
                        # -------------------------------------

                        fig.add_trace(
                            go.Scatter(
                                x=forecast_chart[
                                    forecast_date_column
                                ],

                                y=forecast_chart[
                                    forecast_value_column
                                ],

                                mode="lines+markers",

                                name="Forecast"
                            )
                        )


                        # -------------------------------------
                        # LAYOUT
                        # -------------------------------------

                        fig.update_layout(

                            height=350,

                            margin=dict(
                                l=45,
                                r=20,
                                t=35,
                                b=40
                            ),

                            title=dict(
                                text=(
                                    f"{selected_forecast_metric} "
                                    f"Forecast Trend"
                                ),

                                font=dict(
                                    size=13
                                )
                            ),

                            xaxis=dict(
                                title=dict(
                                    text="Month",
                                    font=dict(
                                        size=10
                                    )
                                ),

                                tickfont=dict(
                                    size=9
                                )
                            ),

                            yaxis=dict(
                                title=dict(
                                    text=(
                                        selected_forecast_metric
                                    ),

                                    font=dict(
                                        size=10
                                    )
                                ),

                                tickfont=dict(
                                    size=9
                                )
                            ),

                            legend=dict(
                                font=dict(
                                    size=9
                                )
                            ),

                            hovermode="x unified"
                        )


                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )


                except Exception as e:

                    st.info(
                        f"ℹ️ Forecast chart unavailable: {e}"
                    )


            # =================================================
            # SUCCESS
            # =================================================

            st.success(
                f"✅ Forecast generated successfully "
                f"using '{selected_forecast_date}' "
                f"and '{selected_forecast_metric}'."
            )


        except ValueError as e:

            st.warning(
                f"⚠️ Forecasting unavailable: {e}"
            )


        except Exception as e:

            st.error(
                f"❌ Forecasting error: {e}"
            )


    else:

        st.info(
            "⚠️ No suitable business metric is "
            "available for forecasting."
        )


else:

    st.info(
        "⚠️ Forecasting requires at least "
        "one date column and one numeric column."
    )


# =========================================================
# BUSINESS Q&A
# =========================================================

st.markdown("---")

st.markdown(
    "## 💬 Ask Your Business Question"
)

st.caption(
    "Ask questions about sales, profit, customers, "
    "orders, categories, regions, discounts, "
    "forecasting, anomalies or business recommendations."
)


question = st.text_input(
    "Your question:",

    placeholder=(
        "Example: Which category has the highest sales?"
    )
)


if question:

    try:

        answer = answer_business_question(

            filtered_df,

            question,

            forecast=selected_dynamic_forecast,

            anomalies=dynamic_anomalies
        )


        st.success(
            answer
        )


    except Exception as e:

        st.warning(
            f"⚠️ Unable to answer this question: {e}"
        )
st.markdown("---")

st.markdown(
    """
    <div style="text-align: center; padding: 20px;">
        <p style="font-size: 14px;">
            Developed by <strong>Meghana Kolla</strong>
        </p>
        <p style="font-size: 12px;">
            AI Business Intelligence Platform
        </p>
    </div>
    """,
    unsafe_allow_html=True
)