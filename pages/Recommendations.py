import streamlit as st
import plotly.express as px
from utils.preprocess import load_data, prepare_data

st.set_page_config(layout="wide")
st.title("Recommendations")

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

product_summary = (
    filtered_df.groupby(["product_id", "category"], as_index=False)
    .agg(
        units_sold=("units_sold", "sum"),
        revenue=("revenue", "sum"),
        avg_price=("price", "mean"),
        avg_inventory=("inventory_level", "mean"),
        avg_discount=("discount_percent", "mean")
    )
)

top_recommended = (
    product_summary.sort_values(
        ["units_sold", "revenue", "avg_inventory"],
        ascending=[False, False, False]
    )
    .head(10)
)

promotion_products = (
    filtered_df[filtered_df["promotion_active"].isin(["true", "1", "yes"])]
    .groupby("product_id", as_index=False)
    .agg(units_sold=("units_sold", "sum"), revenue=("revenue", "sum"))
    .sort_values("units_sold", ascending=False)
    .head(10)
)

low_inventory_products = (
    product_summary.sort_values("avg_inventory", ascending=True)
    .head(10)
)

high_discount_products = (
    product_summary.sort_values("avg_discount", ascending=False)
    .head(10)
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Recommended Products", f"{top_recommended['product_id'].nunique():,}")
col2.metric("Top Demand Units", f"{top_recommended['units_sold'].sum():,}")
col3.metric("Avg Recommended Price", f"{top_recommended['avg_price'].mean():.2f}")
col4.metric("Low Inventory Alerts", f"{low_inventory_products.shape[0]:,}")

st.markdown("---")

fig1 = px.bar(top_recommended, x="product_id", y="units_sold", color="category", title="Top Recommended Products")
st.plotly_chart(fig1, use_container_width=True)

if promotion_products.empty:
    st.info("No promotion-based products available for the selected filters.")
else:
    fig2 = px.bar(promotion_products, x="product_id", y="units_sold", title="Top Promotion-Based Product Picks")
    st.plotly_chart(fig2, use_container_width=True)

fig3 = px.bar(low_inventory_products, x="product_id", y="avg_inventory", color="category", title="Low Inventory Products")
st.plotly_chart(fig3, use_container_width=True)

fig4 = px.bar(high_discount_products, x="product_id", y="avg_discount", color="category", title="High Discount Product Opportunities")
st.plotly_chart(fig4, use_container_width=True)

st.write("Top Recommended Products")
st.dataframe(top_recommended, use_container_width=True)