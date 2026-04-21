CREATE DATABASE IF NOT EXISTS etl_pipeline_db;
USE etl_pipeline_db;

CREATE TABLE IF NOT EXISTS processed_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT,
    name VARCHAR(100),
    department VARCHAR(50),
    salary DECIMAL(10, 2),
    joining_date DATE,
    product VARCHAR(100),
    sales_amount DECIMAL(12, 2),
    region VARCHAR(50),
    salary_range VARCHAR(20),
    bonus DECIMAL(10, 2),
    processed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
