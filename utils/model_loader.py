import joblib

def load_forecasting_model(path="models/demand_forecasting_model.pkl"):
    return joblib.load(path)