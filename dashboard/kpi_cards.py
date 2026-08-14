import streamlit as st


def show_kpis(kpis):

    st.markdown("---")
    st.subheader("📊 Business KPIs")

    # -----------------------------------------
    # ROW 1
    # -----------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "💰 Total Sales",
            (
                f"${kpis['Total Sales']:,.2f}"
                if "Total Sales" in kpis
                else "N/A"
            )
        )

    with col2:
        st.metric(
            "📈 Total Profit",
            (
                f"${kpis['Total Profit']:,.2f}"
                if "Total Profit" in kpis
                else "N/A"
            )
        )

    with col3:
        st.metric(
            "📦 Orders",
            kpis.get("Orders", "N/A")
        )

    with col4:
        st.metric(
            "👥 Customers",
            kpis.get("Customers", "N/A")
        )

    # -----------------------------------------
    # ROW 2 — OPTIONAL KPI
    # -----------------------------------------

    if "Total Quantity" in kpis:

        st.markdown("")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "🔢 Total Quantity",
                f"{kpis['Total Quantity']:,.0f}"
            )