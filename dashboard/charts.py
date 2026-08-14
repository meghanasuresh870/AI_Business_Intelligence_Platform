import streamlit as st
import pandas as pd


# =========================================================
# HELPER — FIND COLUMN DYNAMICALLY
# =========================================================

def _find_column(df, names):

    normalized = {
        str(col).strip().lower().replace("_", " "): col
        for col in df.columns
    }

    for name in names:

        key = (
            str(name)
            .strip()
            .lower()
            .replace("_", " ")
        )

        if key in normalized:
            return normalized[key]

    return None


# =========================================================
# SALES BY CATEGORY
# =========================================================

def sales_by_category_chart(df):

    category_col = _find_column(
        df,
        [
            "Category",
            "Product Category",
            "Product Type"
        ]
    )

    sales_col = _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Total Sales",
            "Total Sale",
            "Revenue",
            "Total Revenue",
            "Amount",
            "Total Amount"
        ]
    )

    if not category_col or not sales_col:

        return

    data = df[
        [category_col, sales_col]
    ].copy()

    data[sales_col] = pd.to_numeric(
        data[sales_col],
        errors="coerce"
    )

    data = data.dropna(
        subset=[
            category_col,
            sales_col
        ]
    )

    if data.empty:
        return

    chart_data = (
        data.groupby(category_col)[sales_col]
        .sum()
        .sort_values(ascending=False)
    )

    st.markdown(
        "### 📊 Sales by Category"
    )

    st.bar_chart(
        chart_data,
        height=280
    )


# =========================================================
# SALES BY REGION
# =========================================================

def sales_by_region_chart(df):

    region_col = _find_column(
        df,
        [
            "Region",
            "Area",
            "Territory",
            "Zone"
        ]
    )

    sales_col = _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Total Sales",
            "Total Sale",
            "Revenue",
            "Total Revenue",
            "Amount",
            "Total Amount"
        ]
    )

    if not region_col or not sales_col:

        return

    data = df[
        [region_col, sales_col]
    ].copy()

    data[sales_col] = pd.to_numeric(
        data[sales_col],
        errors="coerce"
    )

    data = data.dropna(
        subset=[
            region_col,
            sales_col
        ]
    )

    if data.empty:
        return

    chart_data = (
        data.groupby(region_col)[sales_col]
        .sum()
        .sort_values(ascending=False)
    )

    st.markdown(
        "### 🌍 Sales by Region"
    )

    st.bar_chart(
        chart_data,
        height=280
    )


# =========================================================
# MONTHLY SALES
# =========================================================

def monthly_sales_chart(df):

    date_col = _find_column(
        df,
        [
            "Order Date",
            "Sale Date",
            "Sales Date",
            "Transaction Date",
            "Invoice Date",
            "Purchase Date",
            "Date"
        ]
    )

    sales_col = _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Total Sales",
            "Total Sale",
            "Revenue",
            "Total Revenue",
            "Amount",
            "Total Amount"
        ]
    )

    if not date_col or not sales_col:

        return

    data = df[
        [date_col, sales_col]
    ].copy()

    data[date_col] = pd.to_datetime(
        data[date_col],
        errors="coerce"
    )

    data[sales_col] = pd.to_numeric(
        data[sales_col],
        errors="coerce"
    )

    data = data.dropna(
        subset=[
            date_col,
            sales_col
        ]
    )

    if data.empty:
        return

    data["Month"] = (
        data[date_col]
        .dt.to_period("M")
        .astype(str)
    )

    monthly = (
        data.groupby("Month")[sales_col]
        .sum()
    )

    st.markdown(
        "### 📈 Monthly Sales Trend"
    )

    st.line_chart(
        monthly,
        height=280
    )


# =========================================================
# PROFIT BY CATEGORY
# =========================================================

def profit_by_category_chart(df):

    category_col = _find_column(
        df,
        [
            "Category",
            "Product Category",
            "Product Type"
        ]
    )

    profit_col = _find_column(
        df,
        [
            "Profit",
            "Net Profit",
            "Gross Profit"
        ]
    )

    if not category_col or not profit_col:

        return

    data = df[
        [category_col, profit_col]
    ].copy()

    data[profit_col] = pd.to_numeric(
        data[profit_col],
        errors="coerce"
    )

    data = data.dropna(
        subset=[
            category_col,
            profit_col
        ]
    )

    if data.empty:
        return

    chart_data = (
        data.groupby(category_col)[profit_col]
        .sum()
        .sort_values(ascending=False)
    )

    st.markdown(
        "### 💰 Profit by Category"
    )

    st.bar_chart(
        chart_data,
        height=280
    )


# =========================================================
# TOP PRODUCTS
# =========================================================

def top_products_chart(df):

    product_col = _find_column(
        df,
        [
            "Product Name",
            "Product",
            "Product Name",
            "Item",
            "Item Name"
        ]
    )

    sales_col = _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Total Sales",
            "Total Sale",
            "Revenue",
            "Total Revenue",
            "Amount",
            "Total Amount"
        ]
    )

    if not product_col or not sales_col:

        return

    data = df[
        [product_col, sales_col]
    ].copy()

    data[sales_col] = pd.to_numeric(
        data[sales_col],
        errors="coerce"
    )

    data = data.dropna(
        subset=[
            product_col,
            sales_col
        ]
    )

    if data.empty:
        return

    chart_data = (
        data.groupby(product_col)[sales_col]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.markdown(
        "### 🏆 Top 10 Products by Sales"
    )

    st.bar_chart(
        chart_data,
        height=300
    )