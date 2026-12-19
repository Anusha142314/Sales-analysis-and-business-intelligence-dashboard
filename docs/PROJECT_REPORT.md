# Sales Analysis and Business Intelligence Dashboard
## Final-Year Project Report

### Abstract
Sales transactions contain useful signals about revenue, profitability, product demand, customer segments and regional performance, but raw tables are difficult to interpret quickly. This project develops a reproducible sales analytics workflow and interactive BI dashboard using Python, Pandas, Plotly and Streamlit. A 1,800-row synthetic dataset is validated, summarized and explored through KPIs and interactive charts. SQL analysis queries, a Jupyter EDA notebook and Power BI integration instructions demonstrate complementary BI approaches. The data is generated for education and is not real company data.

### 1. Introduction
Organizations use sales analysis to monitor performance, evaluate product and region contribution, and understand customer purchasing patterns. Business intelligence transforms transactional data into metrics and visual summaries that support evidence-based decisions.

### 2. Problem Statement
Manual analysis of sales records makes it challenging to monitor revenue and profit trends, compare regions and products, identify high-performing categories and understand customer segments. A unified, interactive dashboard is required to make this analysis accessible and filterable.

### 3. Objectives
- Build a reproducible 1,800-row sales dataset.
- Clean, validate and analyze records using Pandas.
- Calculate sales, profit, margin, orders, units, customers and average order value.
- Explore monthly trends, categories, products, regions, segments and discount levels.
- Build an interactive Streamlit dashboard with filters, charts and CSV export.
- Provide SQL analysis, a Jupyter EDA notebook and Power BI integration guide.
- Document architecture, installation, testing, limitations and future scope.

### 4. Scope
This is a local portfolio and academic demonstration using CSV data. It provides descriptive analysis and visual exploration. It does not connect to a live ERP/database, use actual customer data, implement authentication, or claim forecasting capability.

### 5. Technologies
Python 3.10+, Pandas, NumPy, Streamlit, Plotly, Jupyter Notebook, SQL, Power BI Desktop, Git and GitHub.

### 6. Dataset
The generated CSV contains 1,800 rows across 2024–2025 with Order_ID, Order_Date, Customer_ID, Segment, Region, Category, Product, Quantity, Sales, Discount and Profit. Order IDs are generated uniquely; a fixed random seed makes the generator reproducible. Prices, discounts and profit rates are simulated.

### 7. System Architecture
Synthetic CSV → Pandas validation and type conversion → derived month and grouped analysis → KPI calculations → Plotly charts → Streamlit filters, KPI cards, charts, detail table and CSV export. SQL scripts and Power BI instructions provide additional analysis/reporting paths.

### 8. Methodology
1. Generate or load the dataset.
2. Validate required columns and parse dates/numeric values.
3. Drop rows missing core fields and exclude negative sales.
4. Derive a year-month field.
5. Filter by date, region, category and segment.
6. Calculate aggregate KPIs and grouped summaries.
7. Visualize monthly, category, regional, product and segment results.
8. Inspect records and export the filtered dataset.
9. Validate analysis functions using automated unit tests.

### 9. Project Modules
- Dataset generator: reproducible synthetic 1,800-row CSV.
- Data preparation: schema validation, type conversion and invalid-row handling.
- KPI analysis: sales, profit, margin, orders, units, customers and average order value.
- Exploratory analysis: Pandas groupings and monthly trends in a notebook.
- Dashboard: sidebar filters, KPI cards, Plotly charts, detail records and CSV download.
- SQL module: KPI, monthly, region, category, product, customer, discount and segment queries.
- Power BI guide: CSV import, data types, DAX measures and suggested report pages.
- Testing: checks for dataset shape, unique order IDs, positive measures and KPI/grouping consistency.

### 10. KPI Definitions
- Total Sales = SUM(Sales).
- Total Profit = SUM(Profit).
- Profit Margin (%) = Total Profit / Total Sales × 100.
- Orders = distinct Order_ID count.
- Units Sold = SUM(Quantity).
- Customers = distinct Customer_ID count.
- Average Order Value = Total Sales / distinct Orders.

### 11. Results and Discussion
The application summarizes the generated dataset and supports interactive comparisons of selected date ranges, regions, categories and customer segments. Exact numerical findings should be obtained from the generated CSV by running the analysis script or notebook. As the records are synthetic, observed patterns are illustrative and should not be represented as real business outcomes. Add local dashboard screenshots to the README after running the app.

### 12. Testing
Automated tests in tests/test_analysis.py cover row count, order ID uniqueness, positive sales/profit, KPI consistency, region grouping and monthly ordering. Run:
`python -m unittest discover -s tests`
Live browser interaction and Power BI refresh/publish require manual verification in the local environment.

### 13. Limitations
The data is synthetic, and a local CSV is used instead of a live database. The dashboard is intended for local demo use and has no authentication, scheduled refresh or real-company validation. Power BI publication requires account/workspace and user configuration.

### 14. Future Scope
- Database integration and automated refresh.
- RFM customer segmentation and cohort analysis.
- Sales forecasting with time-series validation.
- Role-based access and audit logs.
- Power BI Service/cloud refresh and deployment.
- Data-quality alerts and business-specific metrics.

### 15. Conclusion
The project demonstrates an end-to-end introductory BI workflow from dataset generation and data preparation to KPI analysis, interactive visualization, SQL exploration and Power BI handoff. It provides a reproducible foundation for a final-year academic presentation and data analytics portfolio.

## Local execution
```bash
python -m pip install -r requirements.txt
python scripts/generate_dataset.py
python scripts/analysis.py
python -m unittest discover -s tests
streamlit run app.py
```
