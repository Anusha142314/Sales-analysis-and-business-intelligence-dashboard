-- Compatible with PostgreSQL-style SQL. Rename table/columns to match your database.
-- 1) Overall KPI summary
SELECT SUM(Sales) total_sales, SUM(Profit) total_profit,
 COUNT(DISTINCT Order_ID) total_orders, SUM(Quantity) units_sold,
 100.0*SUM(Profit)/NULLIF(SUM(Sales),0) profit_margin_pct
FROM sales;

-- 2) Monthly sales and profit
SELECT DATE_TRUNC('month',Order_Date) sales_month,SUM(Sales) sales,SUM(Profit) profit
FROM sales GROUP BY 1 ORDER BY 1;

-- 3) Region performance and margin
SELECT Region,SUM(Sales) sales,SUM(Profit) profit,
 100.0*SUM(Profit)/NULLIF(SUM(Sales),0) margin_pct
FROM sales GROUP BY Region ORDER BY sales DESC;

-- 4) Category performance
SELECT Category,SUM(Sales) sales,SUM(Profit) profit
FROM sales GROUP BY Category ORDER BY sales DESC;

-- 5) Top 10 products by revenue
SELECT Product,SUM(Sales) sales,SUM(Profit) profit
FROM sales GROUP BY Product ORDER BY sales DESC LIMIT 10;

-- 6) Customer value and frequency
SELECT Customer_ID,COUNT(DISTINCT Order_ID) orders,SUM(Sales) customer_sales,SUM(Profit) customer_profit
FROM sales GROUP BY Customer_ID ORDER BY customer_sales DESC;

-- 7) Discount level and margin
SELECT Discount,SUM(Sales) sales,SUM(Profit) profit,
 100.0*SUM(Profit)/NULLIF(SUM(Sales),0) margin_pct
FROM sales GROUP BY Discount ORDER BY Discount;

-- 8) Customer segment mix
SELECT Segment,SUM(Sales) sales,COUNT(DISTINCT Customer_ID) customers
FROM sales GROUP BY Segment ORDER BY sales DESC;
