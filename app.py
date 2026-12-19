from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Sales BI Dashboard", page_icon="📊", layout="wide")
DATA = Path(__file__).parent / "data" / "sales_data.csv"

@st.cache_data
def load_data(path):
    df = pd.read_csv(path, parse_dates=["Order_Date"])
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
    df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df = df.dropna(subset=["Order_Date", "Sales", "Profit"])
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    return df

st.title("📊 Sales Analysis & Business Intelligence")
st.caption("Interactive overview of sales, profitability, products, customers and regions.")
if not DATA.exists():
    st.error("Dataset not found. Run: python scripts/generate_dataset.py")
    st.stop()
df = load_data(DATA)

with st.sidebar:
    st.header("Dashboard Filters")
    dates = st.date_input("Order date range", [df.Order_Date.min().date(), df.Order_Date.max().date()])
    regions = st.multiselect("Region", sorted(df.Region.unique()), default=sorted(df.Region.unique()))
    categories = st.multiselect("Category", sorted(df.Category.unique()), default=sorted(df.Category.unique()))
    segments = st.multiselect("Customer segment", sorted(df.Segment.unique()), default=sorted(df.Segment.unique()))

if len(dates) == 2:
    df = df[df.Order_Date.dt.date.between(dates[0], dates[1])]
df = df[df.Region.isin(regions) & df.Category.isin(categories) & df.Segment.isin(segments)]
if df.empty:
    st.warning("No rows match these filters. Adjust the sidebar selections.")
    st.stop()

sales, profit, orders, qty = df.Sales.sum(), df.Profit.sum(), df.Order_ID.nunique(), df.Quantity.sum()
margin = (profit / sales * 100) if sales else 0
a,b,c,d,e = st.columns(5)
a.metric("Total Sales", f"₹{sales:,.0f}")
b.metric("Total Profit", f"₹{profit:,.0f}")
c.metric("Orders", f"{orders:,}")
d.metric("Units Sold", f"{qty:,}")
e.metric("Profit Margin", f"{margin:.1f}%")

st.subheader("Sales Trends")
monthly = df.groupby("Month", as_index=False).agg(Sales=("Sales","sum"), Profit=("Profit","sum"))
st.plotly_chart(px.line(monthly, x="Month", y=["Sales","Profit"], markers=True, title="Monthly Sales & Profit"), use_container_width=True)
left,right = st.columns(2)
category = df.groupby("Category", as_index=False).Sales.sum().sort_values("Sales", ascending=False)
left.plotly_chart(px.bar(category, x="Category", y="Sales", color="Category", title="Sales by Category"), use_container_width=True)
region = df.groupby("Region", as_index=False).Sales.sum()
right.plotly_chart(px.pie(region, names="Region", values="Sales", hole=.45, title="Regional Sales Mix"), use_container_width=True)
left,right = st.columns(2)
products = df.groupby("Product", as_index=False).agg(Sales=("Sales","sum"), Profit=("Profit","sum")).sort_values("Sales", ascending=False).head(10)
left.plotly_chart(px.bar(products, x="Sales", y="Product", orientation="h", title="Top 10 Products by Sales"), use_container_width=True)
segments_df = df.groupby("Segment", as_index=False).Sales.sum()
right.plotly_chart(px.bar(segments_df, x="Segment", y="Sales", title="Sales by Customer Segment"), use_container_width=True)
st.subheader("Filtered Sales Records")
st.dataframe(df.sort_values("Order_Date", ascending=False), use_container_width=True)
st.download_button("Download filtered data (CSV)", df.to_csv(index=False).encode("utf-8"), "filtered_sales.csv", "text/csv")
st.caption("Demo dataset is synthetic and intended for learning/project demonstration.")
