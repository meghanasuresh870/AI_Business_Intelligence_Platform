import streamlit as st
import plotly.express as px
import pandas as pd

def show_header():

    st.title("📊 AI Business Intelligence Platform")

    st.subheader("🚀 Smart Business Analytics Dashboard")

    st.write(
        "Analyze business performance, generate AI insights, "
        "predict future sales and support business decisions."
    )

def sales_by_category_chart(df):

    category_sales = (
        df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category",
        title="📊 Sales by Category"
    )

    st.plotly_chart(fig, use_container_width=True)


def sales_by_region_chart(df):

    region_sales = (
        df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        region_sales,
        x="Region",
        y="Sales",
        color="Region",
        title="🌍 Sales by Region"
    )

    st.plotly_chart(fig, use_container_width=True)


def monthly_sales_chart(df):

    monthly_sales = (
        df.groupby("Month Name")["Sales"]
        .sum()
        .reset_index()
    )

    month_order = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    monthly_sales["Month Name"] = pd.Categorical(
        monthly_sales["Month Name"],
        categories=month_order,
        ordered=True
    )

    monthly_sales = monthly_sales.sort_values("Month Name")

    fig = px.line(
        monthly_sales,
        x="Month Name",
        y="Sales",
        markers=True,
        title="📈 Monthly Sales Trend"
    )

    st.plotly_chart(fig, use_container_width=True)


def profit_by_category_chart(df):

    profit = (
        df.groupby("Category")["Profit"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        profit,
        names="Category",
        values="Profit",
        title="💰 Profit by Category",
        hole=0.4
    )

    st.plotly_chart(fig, use_container_width=True)


def top_products_chart(df):

    top_products = (
        df.groupby("Product Name")["Sales"]
        .sum()
        .nlargest(10)
        .reset_index()
    )

    top_products = top_products.sort_values("Sales")

    fig = px.bar(
        top_products,
        x="Sales",
        y="Product Name",
        orientation="h",
        title="🏆 Top 10 Products by Sales"
    )

    st.plotly_chart(fig, use_container_width=True)