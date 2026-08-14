def calculate_kpis(df):

    df = df.copy()

    kpis = {}

    # =========================================================
    # TOTAL SALES
    # =========================================================

    if "Sales" in df.columns:

        kpis["Total Sales"] = df["Sales"].sum()

    else:

        kpis["Total Sales"] = 0


    # =========================================================
    # TOTAL PROFIT
    # =========================================================

    if "Profit" in df.columns:

        kpis["Total Profit"] = df["Profit"].sum()

    else:

        kpis["Total Profit"] = 0


    # =========================================================
    # TOTAL ORDERS
    # =========================================================

    if "Order ID" in df.columns:

        kpis["Total Orders"] = df["Order ID"].nunique()

    else:

        # If Order ID doesn't exist,
        # use number of rows as transaction count.

        kpis["Total Orders"] = len(df)


    # =========================================================
    # TOTAL CUSTOMERS
    # =========================================================

    if "Customer ID" in df.columns:

        kpis["Total Customers"] = (
            df["Customer ID"].nunique()
        )

    elif "Customer Name" in df.columns:

        kpis["Total Customers"] = (
            df["Customer Name"].nunique()
        )

    else:

        kpis["Total Customers"] = 0


    # =========================================================
    # AVERAGE SALES
    # =========================================================

    if "Sales" in df.columns and len(df) > 0:

        kpis["Average Sales"] = df["Sales"].mean()

    else:

        kpis["Average Sales"] = 0


    return kpis