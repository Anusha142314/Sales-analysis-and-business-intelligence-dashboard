# Sales Analysis and Business Intelligence Dashboard

An end-to-end portfolio project for exploring sales, profitability, product performance, regional trends and customer segments using Python, Pandas, Plotly, SQL and Streamlit.

## Features
- KPI cards: total sales, total profit, order count, units sold and profit margin
- Date, region, category and segment filters
- Monthly sales/profit trend chart
- Category and regional sales visualizations
- Top 10 products and customer segment analysis
- Interactive detail table and filtered CSV download
- SQL queries for business analysis
- Project report and reproducible dataset generator

## Repository structure
```
├── app.py
├── requirements.txt
├── data/
│   └── sales_data.csv           # Small sample data
├── scripts/
│   └── generate_dataset.py      # Generates 1,800 synthetic rows
├── sql/
│   └── analysis_queries.sql
└── docs/
    └── PROJECT_REPORT.md
```

## Run locally
1. Install Python 3.10+.
2. Clone this repository and open the project folder.
3. Install dependencies: `pip install -r requirements.txt`
4. Generate the full demo dataset: `python scripts/generate_dataset.py`
5. Start the dashboard: `streamlit run app.py`
6. Open the local Streamlit URL shown in your terminal (usually http://localhost:8501).

## Dataset note
The included CSV is a small sample. The generator creates 1,800 reproducible **synthetic** sales records. This is not real company data; use a real, authorized dataset for business conclusions.

## KPI formulas
- Total Sales = SUM(Sales)
- Total Profit = SUM(Profit)
- Orders = DISTINCTCOUNT(Order_ID)
- Units Sold = SUM(Quantity)
- Profit Margin (%) = Total Profit / Total Sales × 100

## Documentation
See [Project Report](docs/PROJECT_REPORT.md) and [SQL analysis queries](sql/analysis_queries.sql).

## Future enhancements
Database connectivity, forecasting, customer RFM analysis, scheduled refresh, deployment and Power BI integration.
