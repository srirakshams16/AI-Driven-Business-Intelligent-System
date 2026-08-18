import pandas as pd

def load_data(path="data/retail_data.csv"):
    return pd.read_csv(path)

def prepare_data(df):
    df = df.drop_duplicates()
    df.columns = df.columns.str.strip()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["promotion_active"] = df["promotion_active"].astype(str).str.strip().str.lower()
    df["revenue"] = df["price"] * df["units_sold"]
    return df