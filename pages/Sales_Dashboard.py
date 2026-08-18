import streamlit as st
from utils.preprocess import load_data, prepare_data
from utils.charts import (
    revenue_by_category_chart,
    units_by_store_chart,
    revenue_trend_chart,
    inventory_by_category_chart
)

st.set_page_config(layout="wide")
st.title("Sales Dashboard")

@st.cache_data
def get_data():
    return prepare_data(load_data())

df = get_data()

category_filter = st.sidebar.multiselect(
    "Category",
    sorted(df["category"].dropna().unique()),
    default=sorted(df["category"].dropna().unique())
)

store_filter = st.sidebar.multiselect(
    "Store",
    sorted(df["store_id"].dropna().unique()),
    default=sorted(df["store_id"].dropna().unique())
)

promo_filter = st.sidebar.multiselect(
    "Promotion",
    sorted(df["promotion_active"].dropna().unique()),
    default=sorted(df["promotion_active"].dropna().unique())
)

filtered_df = df[
    (df["category"].isin(category_filter)) &
    (df["store_id"].isin(store_filter)) &
    (df["promotion_active"].isin(promo_filter))
].copy()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Revenue", f"{filtered_df['revenue'].sum():,.0f}")
col2.metric("Units Sold", f"{filtered_df['units_sold'].sum():,}")
col3.metric("Avg Price", f"{filtered_df['price'].mean():.2f}")
col4.metric("Avg Inventory", f"{filtered_df['inventory_level'].mean():.2f}")

st.markdown("---")

st.plotly_chart(revenue_by_category_chart(filtered_df), use_container_width=True)
st.plotly_chart(units_by_store_chart(filtered_df), use_container_width=True)
st.plotly_chart(revenue_trend_chart(filtered_df), use_container_width=True)
st.plotly_chart(inventory_by_category_chart(filtered_df), use_container_width=True)

st.dataframe(filtered_df.head(20), use_container_width=True)