import pandas as pd


# =========================================================
# NORMALIZE COLUMN NAME
# =========================================================

def _normalize_column_name(column):
    """
    Normalize column names for matching.

    Examples:
        total_sale  -> total sale
        Total Sales -> total sales
        COGS        -> cogs
        Customer_ID -> customer id
    """

    column = str(column).strip().lower()

    column = column.replace("_", " ")
    column = column.replace("-", " ")

    # Remove extra spaces
    column = " ".join(column.split())

    # Remove BOM character if present
    column = column.replace("ï»¿", "")

    return column


# =========================================================
# FIND COLUMN
# =========================================================

def _find_column(df, possible_names):
    """
    Find the actual dataframe column using normalized names.
    """

    normalized_columns = {
        _normalize_column_name(col): col
        for col in df.columns
    }

    for name in possible_names:

        normalized_name = _normalize_column_name(name)

        if normalized_name in normalized_columns:
            return normalized_columns[normalized_name]

    return None


# =========================================================
# DYNAMIC KPI CALCULATION
# =========================================================

def calculate_dynamic_kpis(df):

    kpis = {
        "Rows": len(df),
        "Columns": len(df.columns)
    }

    # =====================================================
    # SALES / REVENUE
    # =====================================================

    sales_column = _find_column(
        df,
        [
            "Sales",
            "Sale",
            "Total Sales",
            "Total Sale",
            "Revenue",
            "Total Revenue",
            "Amount",
            "Total Amount",
            "Total Selling Price",
            "Selling Price"
        ]
    )

    if sales_column:

        sales = pd.to_numeric(
            df[sales_column],
            errors="coerce"
        )

        kpis["Total Sales"] = sales.sum()

    # =====================================================
    # PROFIT
    # =====================================================

    profit_column = _find_column(
        df,
        [
            "Profit",
            "Net Profit",
            "Gross Profit",
            "Profit Amount"
        ]
    )

    if profit_column:

        profit = pd.to_numeric(
            df[profit_column],
            errors="coerce"
        )

        kpis["Total Profit"] = profit.sum()

    # =====================================================
    # QUANTITY
    # =====================================================

    quantity_column = _find_column(
        df,
        [
            "Quantity",
            "Quantiy",
            "Qty",
            "Units",
            "Units Sold",
            "Number of Units"
        ]
    )

    if quantity_column:

        quantity = pd.to_numeric(
            df[quantity_column],
            errors="coerce"
        )

        kpis["Total Quantity"] = quantity.sum()

    # =====================================================
    # CUSTOMERS
    # =====================================================

    customer_column = _find_column(
        df,
        [
            "Customer ID",
            "Customer",
            "CustomerID",
            "Client ID",
            "Client",
            "Buyer ID",
            "Buyer"
        ]
    )

    if customer_column:

        kpis["Customers"] = (
            df[customer_column]
            .dropna()
            .nunique()
        )

    # =====================================================
    # ORDERS / TRANSACTIONS
    # =====================================================

    order_column = _find_column(
        df,
        [
            "Order ID",
            "OrderID",
            "Transaction ID",
            "Transactions ID",
            "TransactionID",
            "Invoice ID",
            "InvoiceID",
            "Bill ID",
            "Receipt ID"
        ]
    )

    if order_column:

        kpis["Orders"] = (
            df[order_column]
            .dropna()
            .nunique()
        )

    else:

        # No order/transaction column.
        # Use rows as fallback.
        kpis["Orders"] = len(df)

    # =====================================================
    # RETURN
    # =====================================================

    return kpis