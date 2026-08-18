import streamlit as st
import plotly.express as px
import pandas as pd
import numpy as np
from utils.preprocess import load_data, prepare_data
from utils.model_loader import load_forecasting_model

st.set_page_config(layout="wide")
st.title("Demand Forecasting")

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

forecast_days = st.sidebar.slider("Forecast Days", 7, 30, 14)

filtered_df = df[
    (df["category"].isin(category_filter)) &
    (df["store_id"].isin(store_filter))
].copy()

daily_demand = (
    filtered_df.groupby("date", as_index=False)["units_sold"]
    .sum()
    .sort_values("date")
    .dropna()
)

daily_demand["day_number"] = np.arange(len(daily_demand))

model = load_forecasting_model()

future_days = np.arange(len(daily_demand), len(daily_demand) + forecast_days).reshape(-1, 1)
future_predictions = model.predict(future_days)

forecast_df = pd.DataFrame(
    {
        "date": pd.date_range(start=daily_demand["date"].max() + pd.Timedelta(days=1), periods=forecast_days),
        "forecast_units_sold": future_predictions
    }
)

history_fig = px.line(daily_demand, x="date", y="units_sold", title="Historical Demand")
st.plotly_chart(history_fig, use_container_width=True)

forecast_fig = px.line(forecast_df, x="date", y="forecast_units_sold", title="Forecasted Demand")
st.plotly_chart(forecast_fig, use_container_width=True)

combined_df = pd.DataFrame(
    {
        "date": list(daily_demand["date"]) + list(forecast_df["date"]),
        "value": list(daily_demand["units_sold"]) + list(forecast_df["forecast_units_sold"]),
        "type": ["Historical"] * len(daily_demand) + ["Forecast"] * len(forecast_df)
    }
)

combined_fig = px.line(combined_df, x="date", y="value", color="type", title="Historical and Forecast Demand")
st.plotly_chart(combined_fig, use_container_width=True)

col1, col2, col3 = st.columns(3)
col1.metric("Historical Days", f"{len(daily_demand):,}")
col2.metric("Forecast Days", f"{forecast_days}")
col3.metric("Avg Forecast Demand", f"{forecast_df['forecast_units_sold'].mean():.2f}")

st.dataframe(forecast_df, use_container_width=True)