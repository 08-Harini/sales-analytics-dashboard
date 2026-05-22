CREATE DATABASE IF NOT EXISTS sales_dashboard;
USE sales_dashboard;

DROP TABLE IF EXISTS sales_data;

CREATE TABLE sales_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    salesperson VARCHAR(100),
    product VARCHAR(100),
    region VARCHAR(50),
    customer VARCHAR(100),
    sale_date DATE,
    item_cost DECIMAL(12,2),
    no_items INT,
    total_cost DECIMAL(12,2),
    selling_price DECIMAL(12,2),
    revenue DECIMAL(12,2),
    profit DECIMAL(12,2),
    profit_margin DECIMAL(8,2),
    year INT,
    month VARCHAR(20)
);
