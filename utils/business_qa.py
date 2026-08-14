import pandas as pd


# =========================================================
# NORMALIZE COLUMN NAME
# =========================================================

def _normalize_column_name(column):

    column = str(column).strip().lower()

    column = (
        column
        .replace("_", " ")
        .replace("-", " ")
    )

    column = " ".join(column.split())

    return column


# =========================================================
# FIND COLUMN BY EXACT NORMALIZED NAME
# =========================================================

def _find_column(df, possible_names):

    normalized_columns = {
        _normalize_column_name(col): col
        for col in df.columns
    }

    for name in possible_names:

        normalized_name = _normalize_column_name(name)

        if normalized_name in normalized_columns:

            return normalized_columns[
                normalized_name
            ]

    return None


# =========================================================
# FIND SALES / REVENUE COLUMN
# =========================================================

def _find_sales_column(df):

    return _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Total Sales",
            "Total Sale",
            "Revenue",
            "Total Revenue",
            "Total Revenue Amount",
            "Total Sale Amount",
            "Sales Amount",
            "Amount",
            "Total Amount",
            "Net Sales",
            "Gross Sales",
            "Income",
            "Turnover"
        ]
    )


# =========================================================
# FIND PROFIT COLUMN
# =========================================================

def _find_profit_column(df):

    return _find_column(
        df,
        [
            "Profit",
            "Net Profit",
            "Gross Profit",
            "Profit Amount",
            "Net Income",
            "Profit Value"
        ]
    )


# =========================================================
# FIND QUANTITY COLUMN
# =========================================================

def _find_quantity_column(df):

    return _find_column(
        df,
        [
            "Quantity",
            "Quantiy",
            "Qty",
            "Units",
            "Units Sold",
            "Number of Units",
            "Total Quantity"
        ]
    )


# =========================================================
# FIND CUSTOMER COLUMN
# =========================================================

def _find_customer_column(df):

    return _find_column(
        df,
        [
            "Customer ID",
            "Customer Id",
            "CustomerID",
            "Customer",
            "Client ID",
            "Client",
            "Buyer ID",
            "Customer Number"
        ]
    )


# =========================================================
# FIND ORDER / TRANSACTION COLUMN
# =========================================================

def _find_order_column(df):

    return _find_column(
        df,
        [
            "Order ID",
            "Order Id",
            "OrderID",
            "Transaction ID",
            "Transaction Id",
            "TransactionID",
            "Transactions ID",
            "Invoice ID",
            "Invoice Id",
            "Receipt ID",
            "Receipt Id",
            "Order Number",
            "Transaction Number"
        ]
    )


# =========================================================
# FIND CATEGORY COLUMN
# =========================================================

def _find_category_column(df):

    return _find_column(
        df,
        [
            "Category",
            "Product Category",
            "Product Type",
            "Product",
            "Item Category",
            "Item Type"
        ]
    )


# =========================================================
# FIND REGION COLUMN
# =========================================================

def _find_region_column(df):

    return _find_column(
        df,
        [
            "Region",
            "Area",
            "Territory",
            "Zone",
            "Location"
        ]
    )


# =========================================================
# FIND GENDER COLUMN
# =========================================================

def _find_gender_column(df):

    return _find_column(
        df,
        [
            "Gender",
            "Sex"
        ]
    )


# =========================================================
# SAFE NUMERIC CONVERSION
# =========================================================

def _numeric_series(df, column):

    if not column:
        return None

    return pd.to_numeric(
        df[column],
        errors="coerce"
    )


# =========================================================
# GROUP AND RANK
# =========================================================

def _group_metric(
    df,
    group_column,
    metric_column,
    ascending=False
):

    if not group_column or not metric_column:
        return None

    if (
        group_column not in df.columns
        or metric_column not in df.columns
    ):
        return None

    data = df[
        [
            group_column,
            metric_column
        ]
    ].copy()

    data[metric_column] = pd.to_numeric(
        data[metric_column],
        errors="coerce"
    )

    data = data.dropna(
        subset=[
            group_column,
            metric_column
        ]
    )

    if data.empty:
        return None

    result = (
        data
        .groupby(group_column)[metric_column]
        .sum()
        .sort_values(
            ascending=ascending
        )
    )

    if result.empty:
        return None

    return result


# =========================================================
# BUSINESS QUESTION ANSWER
# =========================================================

def answer_business_question(
    df,
    question,
    forecast=None,
    anomalies=None
):

    # =====================================================
    # VALIDATION
    # =====================================================

    if df is None or df.empty:

        return (
            "ℹ️ No data is available to answer "
            "this question."
        )

    if not question or not question.strip():

        return (
            "⚠️ Please enter a business question."
        )

    question = question.lower().strip()

    # =====================================================
    # FIND BUSINESS COLUMNS
    # =====================================================

    sales_column = _find_sales_column(df)

    profit_column = _find_profit_column(df)

    quantity_column = _find_quantity_column(df)

    customer_column = _find_customer_column(df)

    order_column = _find_order_column(df)

    category_column = _find_category_column(df)

    region_column = _find_region_column(df)

    gender_column = _find_gender_column(df)

    # =====================================================
    # 1. HIGHEST SALES CATEGORY / DIMENSION
    # =====================================================

    if (
        "highest sales category" in question
        or "best category" in question
        or "category has the highest sales" in question
        or "highest selling category" in question
        or "top category" in question
    ):

        if sales_column and category_column:

            result = _group_metric(
                df,
                category_column,
                sales_column,
                ascending=False
            )

            if result is not None:

                category = result.index[0]
                sales = result.iloc[0]

                return (
                    f"📊 {category} has the highest "
                    f"sales with ${sales:,.2f}."
                )

        return (
            "⚠️ Category and sales/revenue columns "
            "are required for this analysis."
        )

    # =====================================================
    # 2. HIGHEST PROFIT CATEGORY
    # =====================================================

    if (
        "highest profit category" in question
        or "best profit category" in question
        or "category has the highest profit" in question
        or "highest profit" in question
    ):

        if profit_column and category_column:

            result = _group_metric(
                df,
                category_column,
                profit_column,
                ascending=False
            )

            if result is not None:

                category = result.index[0]
                profit = result.iloc[0]

                return (
                    f"📈 {category} has the highest "
                    f"profit with ${profit:,.2f}."
                )

        return (
            "⚠️ Category and profit columns "
            "are required for this analysis."
        )

    # =====================================================
    # 3. LOWEST SALES CATEGORY
    # =====================================================

    if (
        "lowest sales category" in question
        or "worst category" in question
        or "category has the lowest sales" in question
        or "lowest selling category" in question
    ):

        if sales_column and category_column:

            result = _group_metric(
                df,
                category_column,
                sales_column,
                ascending=True
            )

            if result is not None:

                category = result.index[0]
                sales = result.iloc[0]

                return (
                    f"📉 {category} has the lowest "
                    f"sales with ${sales:,.2f}."
                )

        return (
            "⚠️ Category and sales/revenue columns "
            "are required for this analysis."
        )

    # =====================================================
    # 4. LOWEST PROFIT CATEGORY
    # =====================================================

    if (
        "lowest profit category" in question
        or "least profit category" in question
        or "category has the lowest profit" in question
        or "lowest profit" in question
        or "worst profit" in question
    ):

        if profit_column and category_column:

            result = _group_metric(
                df,
                category_column,
                profit_column,
                ascending=True
            )

            if result is not None:

                category = result.index[0]
                profit = result.iloc[0]

                return (
                    f"⚠️ {category} has the lowest "
                    f"profit with ${profit:,.2f}."
                )

        return (
            "⚠️ Category and profit columns "
            "are required for this analysis."
        )

    # =====================================================
    # 5. REGION WITH HIGHEST SALES
    # =====================================================

    if (
        "highest sales region" in question
        or "region has the highest sales" in question
        or "best region by sales" in question
        or "top region" in question
    ):

        if sales_column and region_column:

            result = _group_metric(
                df,
                region_column,
                sales_column,
                ascending=False
            )

            if result is not None:

                region = result.index[0]
                sales = result.iloc[0]

                return (
                    f"🌍 {region} has the highest "
                    f"sales with ${sales:,.2f}."
                )

        return (
            "⚠️ Region and sales/revenue columns "
            "are required."
        )

    # =====================================================
    # 6. REGION WITH HIGHEST PROFIT
    # =====================================================

    if (
        "highest profit region" in question
        or "region has the highest profit" in question
        or "best region by profit" in question
    ):

        if profit_column and region_column:

            result = _group_metric(
                df,
                region_column,
                profit_column,
                ascending=False
            )

            if result is not None:

                region = result.index[0]
                profit = result.iloc[0]

                return (
                    f"🌍 {region} has the highest "
                    f"profit with ${profit:,.2f}."
                )

        return (
            "⚠️ Region and profit columns "
            "are required."
        )

    # =====================================================
    # 7. GENDER WITH HIGHEST SALES
    # =====================================================

    if (
        "highest sales by gender" in question
        or "gender has the highest sales" in question
        or "best gender by sales" in question
    ):

        if sales_column and gender_column:

            result = _group_metric(
                df,
                gender_column,
                sales_column,
                ascending=False
            )

            if result is not None:

                gender = result.index[0]
                sales = result.iloc[0]

                return (
                    f"👤 {gender} has the highest "
                    f"sales with ${sales:,.2f}."
                )

        return (
            "⚠️ Gender and sales/revenue columns "
            "are required."
        )

    # =====================================================
    # 8. TOTAL SALES / REVENUE
    # =====================================================

    if (
        "total sales" in question
        or "total sale" in question
        or "total revenue" in question
        or question == "sales"
        or question == "revenue"
        or "how much sales" in question
    ):

        if sales_column:

            sales = _numeric_series(
                df,
                sales_column
            ).sum()

            return (
                f"💰 Total sales/revenue is "
                f"${sales:,.2f}."
            )

        return (
            "⚠️ Sales or revenue column is "
            "not available in this dataset."
        )

    # =====================================================
    # 9. TOTAL PROFIT
    # =====================================================

    if (
        question == "profit"
        or "total profit" in question
        or "total net profit" in question
        or "how much profit" in question
    ):

        if profit_column:

            profit = _numeric_series(
                df,
                profit_column
            ).sum()

            return (
                f"📈 Total profit is "
                f"${profit:,.2f}."
            )

        return (
            "⚠️ Profit column is not available "
            "in this dataset."
        )

    # =====================================================
    # 10. TOTAL QUANTITY
    # =====================================================

    if (
        "quantity" in question
        or "units sold" in question
        or "total units" in question
        or "number of units" in question
    ):

        if quantity_column:

            quantity = _numeric_series(
                df,
                quantity_column
            ).sum()

            return (
                f"📦 Total quantity/units sold is "
                f"{quantity:,.0f}."
            )

        return (
            "⚠️ Quantity column is not available "
            "in this dataset."
        )

    # =====================================================
    # 11. UNIQUE CUSTOMERS
    # =====================================================

    if (
        "customers" in question
        or "customer count" in question
        or "number of customers" in question
        or "unique customers" in question
    ):

        if customer_column:

            customers = (
                df[customer_column]
                .nunique()
            )

            return (
                f"👥 Total unique customers are "
                f"{customers:,}."
            )

        return (
            "⚠️ Customer ID column is not available "
            "in this dataset."
        )

    # =====================================================
    # 12. ORDERS / TRANSACTIONS
    # =====================================================

    if (
        "orders" in question
        or "order count" in question
        or "number of orders" in question
        or "transactions" in question
        or "transaction count" in question
    ):

        if order_column:

            orders = (
                df[order_column]
                .nunique()
            )

        else:

            orders = len(df)

        return (
            f"🧾 Total orders/transactions are "
            f"{orders:,}."
        )

    # =====================================================
    # 13. REGION SALES
    # =====================================================

    if (
        "region" in question
        and (
            "sales" in question
            or "revenue" in question
        )
    ):

        if sales_column and region_column:

            result = _group_metric(
                df,
                region_column,
                sales_column,
                ascending=False
            )

            if result is not None:

                region = result.index[0]
                sales = result.iloc[0]

                return (
                    f"🌍 {region} has the highest "
                    f"sales with ${sales:,.2f}."
                )

        return (
            "⚠️ Region and sales columns "
            "are required."
        )

    # =====================================================
    # 14. FORECAST
    # =====================================================

    if (
        "forecast" in question
        or "future sales" in question
        or "future revenue" in question
        or "next month" in question
        or "next months" in question
        or "future" in question
    ):

        if forecast is not None:

            try:

                if isinstance(
                    forecast,
                    tuple
                ):

                    forecast = forecast[-1]

                if isinstance(
                    forecast,
                    pd.DataFrame
                ):

                    if not forecast.empty:

                        return (
                            "🔮 Forecast has been "
                            "generated for the upcoming "
                            "periods. Please check the "
                            "Dynamic Forecasting section "
                            "below."
                        )

                return (
                    "🔮 Forecast has been generated "
                    "for the upcoming periods."
                )

            except Exception:

                pass

        return (
            "⚠️ Forecast is not available "
            "for this dataset."
        )

    # =====================================================
    # 15. ANOMALIES
    # =====================================================

    if (
        "anomal" in question
        or "unusual" in question
        or "outlier" in question
        or "abnormal" in question
    ):

        if anomalies is not None:

            try:

                count = len(anomalies)

                if count == 0:

                    return (
                        "✅ No unusual data changes "
                        "were detected."
                    )

                return (
                    f"🚨 {count} unusual data changes "
                    f"were detected."
                )

            except Exception:

                pass

        return (
            "ℹ️ No anomaly information is "
            "currently available."
        )

    # =====================================================
    # 16. DATASET SUMMARY
    # =====================================================

    if (
        "summary" in question
        or "overview" in question
        or "dataset details" in question
        or "dataset information" in question
    ):

        return (
            f"📊 Dataset contains "
            f"{len(df):,} rows and "
            f"{len(df.columns):,} columns."
        )

    # =====================================================
    # 17. FALLBACK
    # =====================================================

    return (
        "🤔 I could not understand that "
        "business question.\n\n"
        "Try asking:\n"
        "• What are the total sales?\n"
        "• What is the total profit?\n"
        "• Which category has the highest sales?\n"
        "• Which category has the lowest sales?\n"
        "• Which category has the highest profit?\n"
        "• Which category has the lowest profit?\n"
        "• Which region has the highest sales?\n"
        "• Which region has the highest profit?\n"
        "• What is the total quantity?\n"
        "• How many customers are there?\n"
        "• How many orders are there?\n"
        "• What is the sales forecast?\n"
        "• Are there any anomalies?"
    )