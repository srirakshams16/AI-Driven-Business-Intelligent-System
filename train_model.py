import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from utils.preprocess import load_data, prepare_data

df = prepare_data(load_data())

daily_demand = (
    df.groupby("date", as_index=False)["units_sold"]
    .sum()
    .sort_values("date")
    .dropna()
)

daily_demand["day_number"] = np.arange(len(daily_demand))

X = daily_demand[["day_number"]]
y = daily_demand["units_sold"]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "models/demand_forecasting_model.pkl")
print("Model saved successfully")