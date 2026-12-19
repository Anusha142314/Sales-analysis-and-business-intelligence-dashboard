from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Sales BI | Analytics", page_icon="📈", layout="wide")
ROOT = Path(__file__).parent
DATA_PATH = ROOT / "data" / "sales_data.csv"

st.markdown("""
<style>
.block-container {padding-top: 1.7rem; padding-bottom: 2rem; max-width: 1500px;}
[data-testid="stMetric"] {background: linear-gradient(135deg,#101f3c,#182d50); border:1px solid #2c4264; padding:18px 20px; border-radius:14px;}
[data-testid="stMetricLabel"] p {color:#c5d4ea!important;font-size:0.9rem;}
[data-testid="stMetricValue"] {color:#ffffff!important;}
section[data-testid="stSidebar"] {border-right:1px solid #dce4ee;}
h1 {letter-spacing:-0.03em;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_sales(path):
    df = pd.read_csv(path)
    required = {"Order_ID", "Order_Date", "Customer_ID", "Segment", "Region", "Category", "Product", "Quantity", "Sales", "Discount", "Profit"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset missing required columns: {', '.join(sorted(missing))}")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    for col in ["Quantity", "Sales", "Discount", "Profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Order_ID", "Order_Date", "Sales", "Profit", "Quantity"])
    df = df[df["Sales"] >= 0]
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    return df

st.title("Sales Analysis & Business Intelligence")
st.markdown("**Executive overview**  ·  Revenue, profitability, product mix and regional performance")
if not DATA_PATH.exists():
    st.error("Dataset is missing. Run `python scripts/generate_dataset.py` from the project folder.")
    st.stop()
try:
    raw = load_sales(DATA_PATH)
except Exception as exc:
    st.error(f"Unable to load dataset: {exc}")
    st.stop()
if raw.empty:
    st.error("The dataset has no valid sales records.")
    st.stop()

with st.sidebar:
    st.title("📊 Sales BI")
    st.caption("Explore the sales dataset")
    min_date, max_date = raw.Order_Date.min().date(), raw.Order_Date.max().date()
    date_range = st.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    region_options = sorted(raw.Region.dropna().unique().tolist())
    category_options = sorted(raw.Category.dropna().unique().tolist())
    segment_options = sorted(raw.Segment.dropna().unique().tolist())
    regions = st.multiselect("Region", region_options, default=region_options)
    categories = st.multiselect("Category", category_options, default=category_options)
    segments = st.multiselect("Customer segment", segment_options, default=segment_options)
    st.divider()
    st.caption("Dataset: synthetic demo data • 2024–2025")

df = raw.copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    df = df[df.Order_Date.dt.date.between(date_range[0], date_range[1])]
df = df[df.Region.isin(regions) & df.Category.isin(categories) & df.Segment.isin(segments)]
if df.empty:
    st.warning("No records match the selected filters. Change the date range or selections.")
    st.stop()

sales = df.Sales.sum()
profit = df.Profit.sum()
orders = df.Order_ID.nunique()
units = df.Quantity.sum()
customers = df.Customer_ID.nunique()
margin = profit / sales * 100 if sales else 0
avg_order = sales / orders if orders else 0

st.caption(f"Showing {len(df):,} records · {df.Order_Date.min():%d %b %Y} to {df.Order_Date.max():%d %b %Y}")
k1,k2,k3,k4,k5,k6 = st.columns(6)
k1.metric("Total Sales", f"₹{sales:,.0f}")
k2.metric("Total Profit", f"₹{profit:,.0f}")
k3.metric("Profit Margin", f"{margin:.1f}%")
k4.metric("Orders", f"{orders:,}")
k5.metric("Units Sold", f"{units:,.0f}")
k6.metric("Customers", f"{customers:,}")
st.metric("Average Order Value", f"₹{avg_order:,.0f}")

st.subheader("Sales & Profit Trend")
monthly = df.groupby("Month", as_index=False).agg(Sales=("Sales","sum"), Profit=("Profit","sum"))
fig = px.line(monthly, x="Month", y=["Sales","Profit"], markers=True, template="plotly_white", title="Monthly performance")
fig.update_layout(legend_title_text="", hovermode="x unified")
st.plotly_chart(fig, use_container_width=True)

c1,c2 = st.columns(2)
cat = df.groupby("Category", as_index=False).agg(Sales=("Sales","sum"), Profit=("Profit","sum")).sort_values("Sales",ascending=False)
c1.plotly_chart(px.bar(cat, x="Category", y="Sales", color="Category", template="plotly_white", title="Sales by Category", text_auto=".2s"), use_container_width=True)
reg = df.groupby("Region", as_index=False).agg(Sales=("Sales","sum"), Profit=("Profit","sum")).sort_values("Sales",ascending=False)
c2.plotly_chart(px.pie(reg, names="Region", values="Sales", hole=.55, template="plotly_white", title="Regional Sales Mix"), use_container_width=True)

c3,c4 = st.columns(2)
top = df.groupby("Product", as_index=False).agg(Sales=("Sales","sum"), Profit=("Profit","sum")).sort_values("Sales",ascending=False).head(10)
c3.plotly_chart(px.bar(top.sort_values("Sales"), x="Sales", y="Product", orientation="h", template="plotly_white", title="Top 10 Products by Sales"), use_container_width=True)
seg = df.groupby("Segment", as_index=False).agg(Sales=("Sales","sum"), Profit=("Profit","sum"))
c4.plotly_chart(px.bar(seg, x="Segment", y="Sales", color="Segment", template="plotly_white", title="Sales by Customer Segment"), use_container_width=True)

st.subheader("Regional & Product Profitability")
c5,c6 = st.columns(2)
c5.plotly_chart(px.bar(reg, x="Region", y="Profit", color="Region", template="plotly_white", title="Profit by Region"), use_container_width=True)
c6.plotly_chart(px.scatter(df.groupby("Product",as_index=False).agg(Sales=("Sales","sum"),Profit=("Profit","sum")), x="Sales",y="Profit",hover_name="Product",template="plotly_white",title="Product Sales vs Profit"), use_container_width=True)

st.subheader("Order-Level Data")
with st.expander("View filtered records", expanded=False):
    st.dataframe(df.sort_values("Order_Date",ascending=False), use_container_width=True, hide_index=True)
st.download_button("⬇ Download filtered data (CSV)", df.to_csv(index=False).encode("utf-8"), "sales_filtered.csv", "text/csv")
st.caption("Portfolio demonstration using generated synthetic records. Not real company data.")
