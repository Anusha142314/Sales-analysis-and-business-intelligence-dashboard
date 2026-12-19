# Sales Analysis and Business Intelligence Dashboard

A portfolio-ready final-year project demonstrating sales data preparation, KPI analysis, exploratory data analysis and an interactive Streamlit BI dashboard.

## Features
- **KPIs:** Sales, profit, profit margin, order count, units sold, customers and average order value.
- **Interactive filters:** Order date range, region, category and customer segment.
- **Visualizations:** Monthly sales/profit trend, category sales, regional sales mix, top products, customer segment, regional profit and product sales-versus-profit.
- **Analysis:** Reusable Pandas functions and Jupyter EDA notebook.
- **Export:** Filtered transaction CSV download.
- **BI extensions:** SQL query library and Power BI integration guide.
- **Tests:** Unit tests for data integrity and analysis logic.

## Screenshots
Add screenshots after running the dashboard locally. Suggested views: executive KPI panel, monthly trend, and product/region analysis. Store images in `docs/screenshots/` and embed them here.

## Architecture
```text
├── app.py                       # Streamlit UI, filters and charts
├── requirements.txt              # Python dependencies
├── data/sales_data.csv            # 1,800-row synthetic dataset
├── scripts/
│   ├── generate_dataset.py       # Reproducible data generation
│   └── analysis.py                # Pandas preparation and KPIs
├── notebooks/sales_eda.ipynb       # Exploratory analysis
├── sql/analysis_queries.sql        # Business analysis queries
├── docs/
│   ├── PROJECT_REPORT.md           # Final-year report
│   └── POWER_BI_GUIDE.md            # Power BI/DAX integration
└── tests/test_analysis.py            # Automated tests
```

## Installation and run
1. Install Python 3.10+.
2. Clone: `git clone https://github.com/Anusha142314/Sales-analysis-and-business-intelligence-dashboard.git`
3. Open folder: `cd Sales-analysis-and-business-intelligence-dashboard`
4. Install packages: `python -m pip install -r requirements.txt`
5. Generate data: `python scripts/generate_dataset.py`
6. Run summaries: `python scripts/analysis.py`
7. Run tests: `python -m unittest discover -s tests`
8. Launch: `streamlit run app.py`
9. Open the local URL Streamlit prints (normally http://localhost:8501).

## Dataset note
The CSV contains 1,800 generated synthetic sales records, not actual business or customer data. It is reproducible and suitable for demonstrations only. Use real data only when authorized and scrub personal/sensitive information.

## KPI formulas
- Total Sales = SUM(Sales)
- Total Profit = SUM(Profit)
- Profit Margin (%) = Total Profit / Total Sales × 100
- Orders = distinct Order_ID count
- Units Sold = SUM(Quantity)
- Customers = distinct Customer_ID count
- Average Order Value = Total Sales / Orders

## Documentation
- [Project report](docs/PROJECT_REPORT.md)
- [Power BI integration guide](docs/POWER_BI_GUIDE.md)
- [SQL analysis queries](sql/analysis_queries.sql)

## Power BI
Import the CSV with Power BI Desktop's Text/CSV connector, set column data types, then use suggested DAX measures and report pages from the Power BI guide. Publishing and scheduled refresh require manual account/workspace setup.

## Testing status
Run the unittest suite locally. Data and code checks can be automated; a live Streamlit browser session and Power BI publishing/refresh still require manual verification.

## Future scope
Database connectivity, RFM/cohort analysis, forecasting, scheduled refresh, access control and cloud deployment.
