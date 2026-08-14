import pandas as pd
import numpy as np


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

def _find_column(
    df,
    possible_names
):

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
# FIND FIRST NUMERIC BUSINESS COLUMN
# =========================================================

def _find_numeric_business_column(
    df,
    excluded=None
):

    excluded = excluded or set()

    for column in df.select_dtypes(
        include="number"
    ).columns:

        normalized = (
            _normalize_column_name(column)
        )

        if normalized not in excluded:

            return column

    return None


# =========================================================
# GENERATE AI BUSINESS INSIGHTS
# =========================================================

def generate_insights(df):

    if df is None or df.empty:

        return [
            "ℹ️ No business insights available "
            "because the dataset is empty."
        ]

    data = df.copy()

    insights = []


    # =====================================================
    # IMPORTANT BUSINESS COLUMNS
    # =====================================================

    sales_column = _find_column(
        data,
        [
            "Sales",
            "Sale",
            "Revenue",
            "Total Sales",
            "Total Revenue",
            "Amount",
            "Total Amount",
            "Net Sales",
            "Turnover",
            "Income"
        ]
    )

    profit_column = _find_column(
        data,
        [
            "Profit",
            "Net Profit",
            "Gross Profit",
            "Operating Profit",
            "Profit Amount"
        ]
    )

    category_column = _find_column(
        data,
        [
            "Category",
            "Product Category",
            "Product Type",
            "Department",
            "Division",
            "Business Unit"
        ]
    )

    region_column = _find_column(
        data,
        [
            "Region",
            "Area",
            "Territory",
            "Zone",
            "Location",
            "Market"
        ]
    )

    discount_column = _find_column(
        data,
        [
            "Discount",
            "Discount %",
            "Discount Percentage"
        ]
    )

    quantity_column = _find_column(
        data,
        [
            "Quantity",
            "Qty",
            "Units",
            "Units Sold",
            "Units Purchased"
        ]
    )


    # =====================================================
    # FIND GENERIC NUMERIC BUSINESS METRIC
    # =====================================================

    if sales_column is None:

        sales_column = (
            _find_numeric_business_column(
                data,
                excluded={
                    "row id",
                    "postal code",
                    "year",
                    "month",
                    "day",
                    "quarter",
                    "shipping days"
                }
            )
        )


    # =====================================================
    # 1. HIGHEST VALUE BY BUSINESS DIMENSION
    # =====================================================

    if (
        sales_column
        and category_column
        and category_column in data.columns
    ):

        temp = data[
            [
                category_column,
                sales_column
            ]
        ].copy()

        temp[sales_column] = pd.to_numeric(
            temp[sales_column],
            errors="coerce"
        )

        temp = temp.dropna(
            subset=[
                category_column,
                sales_column
            ]
        )

        if not temp.empty:

            grouped = (
                temp
                .groupby(
                    category_column
                )[sales_column]
                .sum()
                .sort_values(
                    ascending=False
                )
            )

            if not grouped.empty:

                top_category = grouped.index[0]
                top_value = grouped.iloc[0]

                insights.append(
                    f"📊 Highest {sales_column} "
                    f"segment: {top_category} "
                    f"({top_value:,.2f})"
                )


    # =====================================================
    # 2. HIGHEST SALES / REVENUE BY REGION
    # =====================================================

    if (
        sales_column
        and region_column
        and region_column in data.columns
    ):

        temp = data[
            [
                region_column,
                sales_column
            ]
        ].copy()

        temp[sales_column] = pd.to_numeric(
            temp[sales_column],
            errors="coerce"
        )

        temp = temp.dropna(
            subset=[
                region_column,
                sales_column
            ]
        )

        if not temp.empty:

            grouped = (
                temp
                .groupby(
                    region_column
                )[sales_column]
                .sum()
                .sort_values(
                    ascending=False
                )
            )

            if not grouped.empty:

                top_region = grouped.index[0]
                top_region_value = grouped.iloc[0]

                insights.append(
                    f"🌍 Highest {sales_column} "
                    f"region: {top_region} "
                    f"({top_region_value:,.2f})"
                )


    # =====================================================
    # 3. HIGHEST PROFIT BY REGION
    # =====================================================

    if (
        profit_column
        and region_column
        and region_column in data.columns
    ):

        temp = data[
            [
                region_column,
                profit_column
            ]
        ].copy()

        temp[profit_column] = pd.to_numeric(
            temp[profit_column],
            errors="coerce"
        )

        temp = temp.dropna(
            subset=[
                region_column,
                profit_column
            ]
        )

        if not temp.empty:

            grouped = (
                temp
                .groupby(
                    region_column
                )[profit_column]
                .sum()
                .sort_values(
                    ascending=False
                )
            )

            if not grouped.empty:

                top_region = grouped.index[0]
                top_profit = grouped.iloc[0]

                insights.append(
                    f"💰 Highest Profit Region: "
                    f"{top_region} "
                    f"({top_profit:,.2f})"
                )


    # =====================================================
    # 4. LOWEST PROFIT BUSINESS SEGMENT
    # =====================================================

    if (
        profit_column
        and category_column
    ):

        temp = data[
            [
                category_column,
                profit_column
            ]
        ].copy()

        temp[profit_column] = pd.to_numeric(
            temp[profit_column],
            errors="coerce"
        )

        temp = temp.dropna(
            subset=[
                category_column,
                profit_column
            ]
        )

        if not temp.empty:

            grouped = (
                temp
                .groupby(
                    category_column
                )[profit_column]
                .sum()
                .sort_values(
                    ascending=True
                )
            )

            if not grouped.empty:

                lowest_category = grouped.index[0]
                lowest_profit = grouped.iloc[0]

                insights.append(
                    f"⚠️ Lowest Profit Segment: "
                    f"{lowest_category} "
                    f"({lowest_profit:,.2f})"
                )


    # =====================================================
    # 5. AVERAGE DISCOUNT
    # =====================================================

    if discount_column:

        discount = pd.to_numeric(
            data[discount_column],
            errors="coerce"
        ).dropna()

        if not discount.empty:

            average_discount = discount.mean()

            if average_discount <= 1:

                average_discount *= 100

            insights.append(
                f"💸 Average Discount: "
                f"{average_discount:.2f}%"
            )


    # =====================================================
    # 6. PROFIT MARGIN
    # =====================================================

    if (
        sales_column
        and profit_column
    ):

        sales = pd.to_numeric(
            data[sales_column],
            errors="coerce"
        )

        profit = pd.to_numeric(
            data[profit_column],
            errors="coerce"
        )

        total_sales = sales.sum()
        total_profit = profit.sum()

        if total_sales != 0:

            profit_margin = (
                total_profit
                / total_sales
            ) * 100

            insights.append(
                f"📈 Overall Profit Margin: "
                f"{profit_margin:.2f}%"
            )


    # =====================================================
    # 7. TOTAL QUANTITY
    # =====================================================

    if quantity_column:

        quantity = pd.to_numeric(
            data[quantity_column],
            errors="coerce"
        ).dropna()

        if not quantity.empty:

            total_quantity = quantity.sum()

            insights.append(
                f"📦 Total Quantity: "
                f"{total_quantity:,.0f}"
            )


    # =====================================================
    # 8. DATASET SIZE INSIGHT
    # =====================================================

    if not insights:

        insights.append(
            f"📊 The dataset contains "
            f"{len(data):,} records and "
            f"{len(data.columns):,} columns."
        )


    # =====================================================
    # 9. GENERIC NUMERIC INSIGHT
    # =====================================================

    if len(insights) < 2:

        numeric_columns = (
            data
            .select_dtypes(
                include="number"
            )
            .columns
            .tolist()
        )

        excluded = {
            "row id",
            "postal code",
            "year",
            "month",
            "day",
            "quarter",
            "shipping days"
        }

        numeric_columns = [
            column
            for column in numeric_columns
            if _normalize_column_name(column)
            not in excluded
        ]

        if numeric_columns:

            metric = numeric_columns[0]

            values = pd.to_numeric(
                data[metric],
                errors="coerce"
            ).dropna()

            if not values.empty:

                insights.append(
                    f"📊 Total {metric}: "
                    f"{values.sum():,.2f}"
                )


    # =====================================================
    # FINAL FALLBACK
    # =====================================================

    if not insights:

        insights.append(
            "ℹ️ No sufficient business metrics "
            "were detected for automatic insights."
        )


    return insights