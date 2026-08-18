import streamlit as st
import plotly.express as px
from utils.preprocess import load_data, prepare_data
from utils.charts import top_products_chart, promotion_impact_chart

st.set_page_config(layout="wide")
st.title("Customer Insights")

@st.cache_data
def get_data():
    return prepare_data(load_data())

df = get_data()

category_filter = st.sidebar.multiselect(
    "Category",
    sorted(df["category"].dropna().unique()),
    default=sorted(df["category"].dropna().unique())
)

day_filter = st.sidebar.multiselect(
    "Day of Week",
    sorted(df["day_of_week"].dropna().unique()),
    default=sorted(df["day_of_week"].dropna().unique())
)

promo_filter = st.sidebar.multiselect(
    "Promotion",
    sorted(df["promotion_active"].dropna().unique()),
    default=sorted(df["promotion_active"].dropna().unique())
)

filtered_df = df[
    (df["category"].isin(category_filter)) &
    (df["day_of_week"].isin(day_filter)) &
    (df["promotion_active"].isin(promo_filter))
].copy()

category_performance = (
    filtered_df.groupby("category", as_index=False)
    .agg(units_sold=("units_sold", "sum"), revenue=("revenue", "sum"))
    .sort_values("revenue", ascending=False)
)

weekday_sales = (
    filtered_df.groupby("day_of_week", as_index=False)
    .agg(units_sold=("units_sold", "sum"), revenue=("revenue", "sum"))
)

top_products = (
    filtered_df.groupby("product_id", as_index=False)
    .agg(units_sold=("units_sold", "sum"), revenue=("revenue", "sum"))
    .sort_values("units_sold", ascending=False)
    .head(10)
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Products", f"{filtered_df['product_id'].nunique():,}")
col2.metric("Categories", f"{filtered_df['category'].nunique():,}")
col3.metric("Units Sold", f"{filtered_df['units_sold'].sum():,}")
col4.metric("Revenue", f"{filtered_df['revenue'].sum():,.0f}")

st.markdown("---")

st.plotly_chart(top_products_chart(filtered_df), use_container_width=True)

fig2 = px.bar(category_performance, x="category", y="revenue", title="Category Performance by Revenue")
st.plotly_chart(fig2, use_container_width=True)

st.plotly_chart(promotion_impact_chart(filtered_df), use_container_width=True)

fig4 = px.line(weekday_sales, x="day_of_week", y="units_sold", title="Weekday Sales Pattern")
st.plotly_chart(fig4, use_container_width=True)

st.dataframe(top_products, use_container_width=True)