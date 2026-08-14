import re


# =========================================================
# NORMALIZE COLUMN NAME
# =========================================================

def normalize_column_name(column):
    """
    Convert column names into a common format.

    Examples:
        sale_date   -> sale date
        Sale Date   -> sale date
        total_sale  -> total sale
        Customer-ID -> customer id
    """

    column = str(column).strip().lower()

    # Remove BOM characters
    column = column.replace("\ufeff", "")
    column = column.replace("ï»¿", "")

    # Replace separators
    column = column.replace("_", " ")
    column = column.replace("-", " ")

    # Remove special characters
    column = re.sub(r"[^a-z0-9\s]", " ", column)

    # Remove extra spaces
    column = re.sub(r"\s+", " ", column)

    return column.strip()


# =========================================================
# DETECT BUSINESS COLUMNS
# =========================================================

def detect_business_columns(df):

    columns = list(df.columns)

    normalized = {
        normalize_column_name(col): col
        for col in columns
    }

    result = {
        "date": None,
        "sales": None,
        "profit": None,
        "category": None,
        "region": None,
        "customer": None,
        "order": None,
        "quantity": None,
        "cost": None
    }


    # =====================================================
    # DATE
    # =====================================================

    date_names = [
        "order date",
        "sale date",
        "sales date",
        "transaction date",
        "purchase date",
        "invoice date",
        "billing date",
        "created date",
        "created at",
        "date"
    ]

    for name in date_names:

        if name in normalized:

            result["date"] = normalized[name]

            break


    # =====================================================
    # SALES / REVENUE
    # =====================================================

    sales_names = [
        "sales",
        "sale",
        "total sales",
        "total sale",
        "revenue",
        "total revenue",
        "sales amount",
        "sale amount",
        "revenue amount",
        "total amount",
        "amount",
        "net sales",
        "gross sales",
        "selling price",
        "total price",
        "order value",
        "total value"
    ]

    for name in sales_names:

        if name in normalized:

            result["sales"] = normalized[name]

            break


    # =====================================================
    # PROFIT
    # =====================================================

    profit_names = [
        "profit",
        "net profit",
        "gross profit",
        "profit amount",
        "net income",
        "earnings"
    ]

    for name in profit_names:

        if name in normalized:

            result["profit"] = normalized[name]

            break


    # =====================================================
    # CATEGORY
    # =====================================================

    category_names = [
        "category",
        "product category",
        "product type",
        "item category",
        "product group",
        "department",
        "segment"
    ]

    for name in category_names:

        if name in normalized:

            result["category"] = normalized[name]

            break


    # =====================================================
    # REGION
    # =====================================================

    region_names = [
        "region",
        "area",
        "territory",
        "zone",
        "sales region",
        "location",
        "market"
    ]

    for name in region_names:

        if name in normalized:

            result["region"] = normalized[name]

            break


    # =====================================================
    # CUSTOMER
    # =====================================================

    customer_names = [
        "customer id",
        "customer",
        "customer name",
        "client id",
        "client",
        "client name",
        "buyer id",
        "buyer"
    ]

    for name in customer_names:

        if name in normalized:

            result["customer"] = normalized[name]

            break


    # =====================================================
    # ORDER / TRANSACTION
    # =====================================================

    order_names = [
        "order id",
        "order number",
        "transaction id",
        "transactions id",
        "transaction number",
        "invoice id",
        "invoice number",
        "purchase id"
    ]

    for name in order_names:

        if name in normalized:

            result["order"] = normalized[name]

            break


    # =====================================================
    # QUANTITY
    # =====================================================

    quantity_names = [
        "quantity",
        "quantiy",
        "qty",
        "units",
        "units sold",
        "number of units",
        "items sold",
        "item quantity"
    ]

    for name in quantity_names:

        if name in normalized:

            result["quantity"] = normalized[name]

            break


    # =====================================================
    # COST
    # =====================================================

    cost_names = [
        "cost",
        "cogs",
        "cost of goods sold",
        "cost price",
        "purchase cost",
        "total cost"
    ]

    for name in cost_names:

        if name in normalized:

            result["cost"] = normalized[name]

            break


    return result