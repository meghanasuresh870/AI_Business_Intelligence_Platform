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
# FIND COLUMN DYNAMICALLY
# =========================================================

def _find_column(df, possible_names):

    normalized_columns = {
        _normalize_column_name(column): column
        for column in df.columns
    }

    for name in possible_names:

        normalized_name = _normalize_column_name(name)

        if normalized_name in normalized_columns:

            return normalized_columns[
                normalized_name
            ]

    return None


# =========================================================
# AI DECISION SUPPORT
# =========================================================

def generate_decision_support(df):

    if df is None or df.empty:

        return [
            "ℹ️ No data available to generate "
            "business decision support."
        ]

    df = df.copy()

    decisions = []

    # =====================================================
    # FIND BUSINESS COLUMNS
    # =====================================================

    sales_column = _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Revenue",
            "Total Sales",
            "Total Revenue",
            "Amount",
            "Total Amount"
        ]
    )

    profit_column = _find_column(
        df,
        [
            "Profit",
            "Net Profit",
            "Gross Profit"
        ]
    )

    category_column = _find_column(
        df,
        [
            "Category",
            "Product Category",
            "Product Type",
            "Department",
            "Segment"
        ]
    )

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

    discount_column = _find_column(
        df,
        [
            "Discount",
            "Discount %",
            "Discount Percentage"
        ]
    )

    # =====================================================
    # CONVERT NUMERIC COLUMNS
    # =====================================================

    if sales_column:

        df[sales_column] = pd.to_numeric(
            df[sales_column],
            errors="coerce"
        )

    if profit_column:

        df[profit_column] = pd.to_numeric(
            df[profit_column],
            errors="coerce"
        )

    if discount_column:

        df[discount_column] = pd.to_numeric(
            df[discount_column],
            errors="coerce"
        )

    # =====================================================
    # SALES BY CATEGORY
    # =====================================================

    if sales_column and category_column:

        data = df[
            [
                category_column,
                sales_column
            ]
        ].dropna()

        if not data.empty:

            category_sales = (
                data
                .groupby(category_column)[sales_column]
                .sum()
                .sort_values(
                    ascending=False
                )
            )

            if not category_sales.empty:

                strongest_category = (
                    category_sales.index[0]
                )

                strongest_sales = (
                    category_sales.iloc[0]
                )

                decisions.append(
                    f"📊 {strongest_category} is the strongest "
                    f"category by sales "
                    f"({strongest_sales:,.2f})."
                )

    # =====================================================
    # PROFIT BY CATEGORY
    # =====================================================

    if profit_column and category_column:

        data = df[
            [
                category_column,
                profit_column
            ]
        ].dropna()

        if not data.empty:

            category_profit = (
                data
                .groupby(category_column)[profit_column]
                .sum()
                .sort_values(
                    ascending=False
                )
            )

            if not category_profit.empty:

                # Highest profit
                strongest_profit_category = (
                    category_profit.index[0]
                )

                strongest_profit = (
                    category_profit.iloc[0]
                )

                decisions.append(
                    f"💰 {strongest_profit_category} is the strongest "
                    f"category by profit "
                    f"({strongest_profit:,.2f})."
                )

                # Lowest profit
                lowest_profit_category = (
                    category_profit.index[-1]
                )

                lowest_profit = (
                    category_profit.iloc[-1]
                )

                if (
                    lowest_profit_category
                    != strongest_profit_category
                ):

                    decisions.append(
                        f"⚠️ {lowest_profit_category} requires attention "
                        f"because it has the lowest total profit "
                        f"({lowest_profit:,.2f})."
                    )

    # =====================================================
    # PROFIT BY REGION
    # =====================================================

    if profit_column and region_column:

        data = df[
            [
                region_column,
                profit_column
            ]
        ].dropna()

        if not data.empty:

            region_profit = (
                data
                .groupby(region_column)[profit_column]
                .sum()
                .sort_values(
                    ascending=False
                )
            )

            if not region_profit.empty:

                strongest_region = (
                    region_profit.index[0]
                )

                strongest_region_profit = (
                    region_profit.iloc[0]
                )

                decisions.append(
                    f"🌍 {strongest_region} is the strongest "
                    f"region based on profit "
                    f"({strongest_region_profit:,.2f})."
                )

                lowest_region = (
                    region_profit.index[-1]
                )

                lowest_region_profit = (
                    region_profit.iloc[-1]
                )

                if lowest_region != strongest_region:

                    decisions.append(
                        f"⚠️ {lowest_region} has the lowest regional "
                        f"profit "
                        f"({lowest_region_profit:,.2f}) "
                        f"and should be investigated."
                    )

    # =====================================================
    # DISCOUNT ANALYSIS
    # =====================================================

    if discount_column:

        discount = (
            pd.to_numeric(
                df[discount_column],
                errors="coerce"
            )
            .dropna()
        )

        if not discount.empty:

            average_discount = discount.mean()

            # Handle decimal percentage
            if average_discount <= 1:

                average_discount_percent = (
                    average_discount * 100
                )

            else:

                average_discount_percent = (
                    average_discount
                )

            decisions.append(
                f"💸 Average discount is "
                f"{average_discount_percent:.2f}%."
            )

            # -------------------------------------------------
            # Discount vs Profit relationship
            # -------------------------------------------------

            if profit_column:

                correlation_data = df[
                    [
                        discount_column,
                        profit_column
                    ]
                ].dropna()

                if len(correlation_data) >= 2:

                    correlation = (
                        correlation_data[
                            discount_column
                        ].corr(
                            correlation_data[
                                profit_column
                            ]
                        )
                    )

                    if pd.notna(correlation):

                        if correlation < -0.20:

                            decisions.append(
                                "⚠️ Discount has a negative relationship "
                                "with profit. Review unnecessary "
                                "discounting."
                            )

                        elif correlation > 0.20:

                            decisions.append(
                                "ℹ️ Discount shows a positive relationship "
                                "with profit in this dataset."
                            )

                        else:

                            decisions.append(
                                "ℹ️ Discount has a weak relationship "
                                "with profit in this dataset."
                            )

    # =====================================================
    # PROFIT MARGIN
    # =====================================================

    if sales_column and profit_column:

        valid_data = df[
            [
                sales_column,
                profit_column
            ]
        ].dropna()

        if not valid_data.empty:

            total_sales = (
                valid_data[sales_column]
                .sum()
            )

            total_profit = (
                valid_data[profit_column]
                .sum()
            )

            if total_sales != 0:

                profit_margin = (
                    total_profit
                    / total_sales
                ) * 100

                decisions.append(
                    f"📈 Overall profit margin is "
                    f"{profit_margin:.2f}%."
                )

                # -------------------------------------------------
                # Business recommendation
                # -------------------------------------------------

                if profit_margin < 10:

                    decisions.append(
                        "⚠️ Profit margin is low. "
                        "Focus on improving pricing, "
                        "cost control and low-profit categories."
                    )

                elif profit_margin < 20:

                    decisions.append(
                        "ℹ️ Profit margin is moderate. "
                        "Focus on improving low-profit "
                        "categories and operating efficiency."
                    )

                else:

                    decisions.append(
                        "✅ Profit margin is strong. "
                        "Continue monitoring profitable "
                        "categories and regions."
                    )

    # =====================================================
    # FINAL FALLBACK
    # =====================================================

    if not decisions:

        decisions.append(
            "ℹ️ Not enough business information is available "
            "to generate decision support."
        )

    return decisions