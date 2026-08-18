import streamlit as st

st.set_page_config(
    page_title="AI Driven Business Intelligent System",
    layout="wide"
)

st.title("AI Driven Business Intelligent System")
st.subheader("Retail Use Case")

st.markdown(
    """
    This system is designed to support retail decision-making through interactive dashboards and demand analysis.

    It includes:
    - Sales Dashboard
    - Customer Insights
    - Demand Forecasting
    - Recommendations
    - Inventory

    Use the sidebar to explore each module.
    """
)

col1, col2, col3 = st.columns(3)

with col1:
    st.info("Track revenue, units sold, pricing and product performance.")

with col2:
    st.info("Understand category trends, promotion impact and demand behavior.")

with col3:
    st.info("Monitor stock levels, forecast demand and identify product opportunities.")