import plotly.express as px

def revenue_by_category_chart(df):
    data = df.groupby("category", as_index=False)["revenue"].sum()
    return px.bar(data, x="category", y="revenue", title="Revenue by Category")

def units_by_store_chart(df):
    data = df.groupby("store_id", as_index=False)["units_sold"].sum()
    return px.bar(data, x="store_id", y="units_sold", title="Units Sold by Store")

def revenue_trend_chart(df):
    data = df.groupby("date", as_index=False)["revenue"].sum().sort_values("date")
    return px.line(data, x="date", y="revenue", title="Revenue Trend")

def inventory_by_category_chart(df):
    data = df.groupby("category", as_index=False)["inventory_level"].mean()
    return px.bar(data, x="category", y="inventory_level", title="Inventory by Category")

def top_products_chart(df):
    data = (
        df.groupby("product_id", as_index=False)
        .agg(units_sold=("units_sold", "sum"))
        .sort_values("units_sold", ascending=False)
        .head(10)
    )
    return px.bar(data, x="product_id", y="units_sold", title="Top Products by Units Sold")

def promotion_impact_chart(df):
    data = (
        df.groupby("promotion_active", as_index=False)
        .agg(revenue=("revenue", "sum"))
    )
    return px.bar(data, x="promotion_active", y="revenue", title="Promotion Impact on Revenue")

def inventory_trend_chart(df):
    data = (
        df.groupby("date", as_index=False)
        .agg(inventory_level=("inventory_level", "mean"))
        .sort_values("date")
    )
    return px.line(data, x="date", y="inventory_level", title="Inventory Trend Over Time")

def low_inventory_products_chart(df):
    data = (
        df.groupby("product_id", as_index=False)
        .agg(inventory_level=("inventory_level", "mean"))
        .sort_values("inventory_level", ascending=True)
        .head(15)
    )
    return px.bar(data, x="product_id", y="inventory_level", title="Lowest Inventory Products")