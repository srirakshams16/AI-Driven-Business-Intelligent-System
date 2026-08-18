import streamlit as st
import plotly.express as px
from utils.preprocess import load_data, prepare_data
from utils.charts import inventory_trend_chart, low_inventory_products_chart

st.set_page_config(layout="wide")
st.title("Inventory")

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

day_filter = st.sidebar.multiselect(
    "Day of Week",
    sorted(df["day_of_week"].dropna().unique()),
    default=sorted(df["day_of_week"].dropna().unique())
)

filtered_df = df[
    (df["category"].isin(category_filter)) &
    (df["store_id"].isin(store_filter)) &
    (df["day_of_week"].isin(day_filter))
].copy()

low_stock_threshold = st.sidebar.slider("Low Stock Threshold", 0, 200, 30)

low_stock_df = filtered_df[filtered_df["inventory_level"] <= low_stock_threshold]

inventory_summary = (
    filtered_df.groupby("category", as_index=False)
    .agg(avg_inventory=("inventory_level", "mean"))
    .sort_values("avg_inventory", ascending=False)
)

store_inventory = (
    filtered_df.groupby("store_id", as_index=False)
    .agg(avg_inventory=("inventory_level", "mean"))
    .sort_values("avg_inventory", ascending=False)
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Avg Inventory", f"{filtered_df['inventory_level'].mean():.2f}")
col2.metric("Low Stock Items", f"{low_stock_df.shape[0]:,}")
col3.metric("Stores", f"{filtered_df['store_id'].nunique():,}")
col4.metric("Products", f"{filtered_df['product_id'].nunique():,}")

st.markdown("---")

fig1 = px.bar(inventory_summary, x="category", y="avg_inventory", title="Average Inventory by Category")
st.plotly_chart(fig1, use_container_width=True)

fig2 = px.bar(store_inventory, x="store_id", y="avg_inventory", title="Average Inventory by Store")
st.plotly_chart(fig2, use_container_width=True)

st.plotly_chart(low_inventory_products_chart(filtered_df), use_container_width=True)
st.plotly_chart(inventory_trend_chart(filtered_df), use_container_width=True)

st.write("Low Stock Products")
st.dataframe(low_stock_df, use_container_width=True)