"""Reusable sales data preparation and KPI analysis functions."""
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = ["Order_ID","Order_Date","Customer_ID","Segment","Region","Category","Product","Quantity","Sales","Discount","Profit"]

def load_sales_data(path):
    df = pd.read_csv(path)
    missing = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing: raise ValueError(f"Missing columns: {sorted(missing)}")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    for col in ["Quantity","Sales","Discount","Profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Order_ID","Order_Date","Customer_ID","Sales","Profit","Quantity"])
    df = df[df["Sales"] >= 0].copy()
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    return df

def calculate_kpis(df):
    sales, profit = float(df.Sales.sum()), float(df.Profit.sum())
    orders = int(df.Order_ID.nunique())
    return {"total_sales":sales,"total_profit":profit,"profit_margin_pct":profit/sales*100 if sales else 0.0,
            "orders":orders,"units_sold":int(df.Quantity.sum()),"customers":int(df.Customer_ID.nunique()),
            "average_order_value":sales/orders if orders else 0.0}

def sales_by_dimension(df, dimension):
    if dimension not in df.columns: raise ValueError(f"Unknown dimension: {dimension}")
    return df.groupby(dimension,as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum"),Orders=("Order_ID","nunique")).sort_values("Sales",ascending=False)

def monthly_trend(df):
    return df.groupby("Month",as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum"),Orders=("Order_ID","nunique")).sort_values("Month")

if __name__ == "__main__":
    path=Path(__file__).resolve().parents[1]/"data"/"sales_data.csv"
    data=load_sales_data(path)
    print("Rows:",len(data)); print("KPIs:",calculate_kpis(data))
    print("\nRegion performance:\n",sales_by_dimension(data,"Region").to_string(index=False))
    print("\nCategory performance:\n",sales_by_dimension(data,"Category").to_string(index=False))
