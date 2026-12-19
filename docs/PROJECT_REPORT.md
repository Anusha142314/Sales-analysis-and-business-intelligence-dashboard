# Sales Analysis and Business Intelligence Dashboard
## Project Report

### Abstract
This project presents a data-driven sales analysis and interactive BI dashboard. It consolidates order-level data into business KPIs and visual reports to help users understand sales trends, profitability, product performance, regional contribution and customer segments. Python, Pandas, Plotly and Streamlit are used for data processing and dashboard delivery. The included dataset is synthetic and used for demonstration; findings should not be interpreted as real-company results.

### 1. Introduction
Sales teams need a clear, timely view of revenue, profit, orders and product/region performance. A dashboard reduces manual reporting effort and makes filtered exploration easier.

### 2. Problem Statement
Raw sales records are difficult to interpret quickly. Users need a centralized and interactive view that summarizes performance, highlights trends and allows filtering by date, region, category and customer segment.

### 3. Objectives
- Clean and analyze sales data with Python.
- Calculate sales, profit, orders, units and profit margin KPIs.
- Compare monthly trends, product categories, regions and customer segments.
- Provide an interactive Streamlit dashboard with filters and CSV export.
- Demonstrate equivalent analysis using SQL queries.

### 4. Tools and Technologies
Python 3, Pandas, NumPy, Streamlit, Plotly, SQL, CSV and GitHub.

### 5. Dataset Description
Fields: Order_ID, Order_Date, Customer_ID, Segment, Region, Category, Product, Quantity, Sales, Discount and Profit. A 20-row sample is committed; scripts/generate_dataset.py generates 1,800 reproducible synthetic records across 2024–2025.

### 6. Methodology
1. Load CSV and parse dates/numeric fields.
2. Validate required fields and remove rows missing core date/sales/profit values.
3. Derive month and apply dashboard filters.
4. Calculate aggregate KPIs and grouped summaries.
5. Plot trends and category, region, product and segment comparisons.
6. Export filtered rows for further analysis.

### 7. KPI Definitions
- Total Sales = sum of Sales.
- Total Profit = sum of Profit.
- Orders = distinct Order_ID count.
- Units Sold = sum of Quantity.
- Profit Margin (%) = Total Profit / Total Sales × 100.

### 8. Dashboard Modules
- Sidebar filters: date, region, category, segment.
- KPI cards: sales, profit, orders, units, margin.
- Monthly line chart for sales/profit.
- Category bar chart and regional share pie chart.
- Top ten product chart and customer segment chart.
- Detail table and filtered CSV download.

### 9. SQL Analysis
See sql/analysis_queries.sql for KPI, monthly trend, category, region, top-product, customer and discount queries.

### 10. Results and Discussion
The dashboard enables interactive comparison of selected data slices. Since records are generated synthetically, results depend on the random seed and generated values. No claim of actual business performance is made.

### 11. Limitations and Future Scope
Current version uses a local CSV and synthetic data. Future work can connect a real database, add forecasting, RFM/customer cohort analysis, role-based access, scheduled refresh, Power BI integration and automated data-quality checks.

### 12. Conclusion
The project demonstrates an end-to-end introductory BI workflow from dataset preparation through KPI analysis to an interactive dashboard. It provides a reproducible foundation for portfolio demonstration and further enhancements.

### Run Instructions
Install requirements, generate the full dataset, then launch the app:
```bash
pip install -r requirements.txt
python scripts/generate_dataset.py
streamlit run app.py
```
