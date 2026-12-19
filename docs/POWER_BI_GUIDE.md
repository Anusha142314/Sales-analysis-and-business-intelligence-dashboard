# Power BI Integration Guide

## Import CSV
1. Generate or download `data/sales_data.csv`.
2. Open Power BI Desktop → Get Data → Text/CSV → select the file.
3. Choose Transform Data and set Order_Date to Date; Sales/Profit to Decimal; Quantity to Whole Number; Discount to Decimal.
4. Close & Apply.

## Suggested DAX measures
```DAX
Total Sales = SUM(Sales[Sales])
Total Profit = SUM(Sales[Profit])
Total Orders = DISTINCTCOUNT(Sales[Order_ID])
Units Sold = SUM(Sales[Quantity])
Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)
Average Order Value = DIVIDE([Total Sales], [Total Orders], 0)
```

## Report pages
Executive summary (KPIs and monthly trend), product performance (category and top products), regional performance (sales/profit), customer insights (segment and customer metrics).

## Model and refresh
For a starter report use the CSV as one table. A star schema can split customer, product, date and region dimensions from the sales fact table. Refresh the local CSV in Power BI Desktop after data changes. Publishing and scheduled refresh need a Power BI workspace/account and suitable cloud or gateway setup; these are manual steps.
