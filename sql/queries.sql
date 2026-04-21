SELECT department, COUNT(*) as total_employees, ROUND(AVG(salary), 2) as avg_salary
FROM processed_data
GROUP BY department;

SELECT region, ROUND(SUM(sales_amount), 2) as total_sales
FROM processed_data
GROUP BY region
ORDER BY total_sales DESC;

SELECT product, ROUND(SUM(sales_amount), 2) as total_sales
FROM processed_data
GROUP BY product;
