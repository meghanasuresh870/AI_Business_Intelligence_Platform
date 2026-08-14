import streamlit as st
import plotly.graph_objects as go


def show_sales_forecast(historical, forecast):

    fig = go.Figure()

    # Historical Sales
    fig.add_trace(
        go.Scatter(
            x=historical["Order Date"],
            y=historical["Sales"],
            mode="lines+markers",
            name="Historical Sales"
        )
    )

    # Forecast Sales
    fig.add_trace(
        go.Scatter(
            x=forecast["Order Date"],
            y=forecast["Forecast Sales"],
            mode="lines+markers",
            name="Forecast Sales"
        )
    )

    fig.update_layout(
        title="📈 Sales Forecast",
        xaxis_title="Month",
        yaxis_title="Sales",
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )