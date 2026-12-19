-- 1. Overall business KPIs
SELECT SUM(Sales) AS total_sales, SUM(Profit) AS total_profit,
       COUNT(DISTINCT Order_ID) AS total_orders,
       SUM(Quantity) AS units_sold,
       100.0 * SUM(Profit) / NULLIF(SUM(Sales), 0) AS profit_margin_pct
FROM sales;

-- 2. Monthly sales and profit trend
SELECT DATE_TRUNC('month', Order_Date) AS sales_month,
       SUM(Sales) AS monthly_sales, SUM(Profit) AS monthly_profit
FROM sales GROUP BY 1 ORDER BY 1;

-- 3. Category contribution
SELECT Category, SUM(Sales) AS sales, SUM(Profit) AS profit
FROM sales GROUP BY Category ORDER BY sales DESC;

-- 4. Region performance
SELECT Region, SUM(Sales) AS sales, SUM(Profit) AS profit
FROM sales GROUP BY Region ORDER BY sales DESC;

-- 5. Top ten products
SELECT Product, SUM(Sales) AS sales, SUM(Profit) AS profit
FROM sales GROUP BY Product ORDER BY sales DESC LIMIT 10;

-- 6. Customer value
SELECT Customer_ID, COUNT(DISTINCT Order_ID) AS orders,
       SUM(Sales) AS customer_sales, SUM(Profit) AS customer_profit
FROM sales GROUP BY Customer_ID ORDER BY customer_sales DESC;

-- 7. Discount and profitability analysis
SELECT Discount, SUM(Sales) AS sales, SUM(Profit) AS profit,
       100.0 * SUM(Profit) / NULLIF(SUM(Sales),0) AS margin_pct
FROM sales GROUP BY Discount ORDER BY Discount;
