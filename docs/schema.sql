create database RetailDW;
use database RetailDW;

CREATE OR REPLACE TABLE dim_customer (
    customer_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    gender VARCHAR(10),
    email VARCHAR(100),
    phone VARCHAR(50),  -- increased from 20 to 50
    address VARCHAR(200),
    city VARCHAR(50),
    state VARCHAR(50),
    zip_code VARCHAR(20),
    country VARCHAR(100)
);



CREATE OR REPLACE TABLE dim_store (
    store_id INT PRIMARY KEY,
    store_name VARCHAR(100),
    store_type VARCHAR(20),
    city VARCHAR(50),
    state VARCHAR(50),
    country VARCHAR(100),  -- increased from 50 to 100
    manager VARCHAR(50)
);


CREATE TABLE dim_product (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2),
    stock_quantity INT
);

CREATE TABLE dim_date (
    date_id INT PRIMARY KEY,
    date DATE,
    day_of_week INT,
    month INT,
    quarter INT,
    year INT,
    is_weekend BOOLEAN
);

-- FACT TABLE
CREATE TABLE fact_orders (
    order_id INT PRIMARY KEY,
    customer_id INT REFERENCES dim_customer(customer_id),
    gender VARCHAR(10),
    store_id INT REFERENCES dim_store(store_id),
    product_id INT REFERENCES dim_product(product_id),
    date_id INT REFERENCES dim_date(date_id),
    quantity INT,
    unit_price DECIMAL(10,2),
    total_amount DECIMAL(12,2)
);

select *from fact_orders;

CREATE OR REPLACE FILE FORMAT retail_csv_format
  TYPE = CSV
  FIELD_OPTIONALLY_ENCLOSED_BY='"'
  SKIP_HEADER = 1
  ERROR_ON_COLUMN_COUNT_MISMATCH = FALSE;

    
CREATE OR REPLACE STAGE retail_stage
    FILE_FORMAT = retail_csv_format;
PUT file://C:/Users/nitis_fhvjfmt/Desktop/Abstract%20Project/retail-data-warehouse-project/data/dim_customer.csv @retail_stage;


PUT 'file://C:/Users/nitis_fhvjfmt/Desktop/Abstract_Project/retail-data-warehouse-project/data/dim_customer.csv' @retail_stage;
PUT 'file://C:/Users/nitis_fhvjfmt/Desktop/Abstract_Project/retail-data-warehouse-project/data/dim_store.csv' @retail_stage;
PUT 'file://C:/Users/nitis_fhvjfmt/Desktop/Abstract_Project/retail-data-warehouse-project/data/dim_product.csv' @retail_stage;
PUT 'file://C:/Users/nitis_fhvjfmt/Desktop/Abstract_Project/retail-data-warehouse-project/data/dim_date.csv' @retail_stage;
PUT 'file://C:/Users/nitis_fhvjfmt/Desktop/Abstract_Project/retail-data-warehouse-project/data/fact_orders.csv' @retail_stage;

 --- ad hoc analysis
 -- 1. Total sales by store
 SELECT s.store_name, SUM(f.total_amount) AS total_sales
FROM fact_orders f
JOIN dim_store s ON f.store_id = s.store_id
GROUP BY s.store_name
ORDER BY total_sales DESC;

-- 2. Total sales by product category
SELECT p.category, SUM(f.total_amount) AS total_sales
FROM fact_orders f
JOIN dim_product p ON f.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales DESC;

-- 3. Top 10 customers by total purchase
SELECT c.customer_id, c.first_name, c.last_name, SUM(f.total_amount) AS total_spent
FROM fact_orders f
JOIN dim_customer c ON f.customer_id = c.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name
ORDER BY total_spent DESC
LIMIT 10;

--4. Monthly sales trend
SELECT d.year, d.month, SUM(f.total_amount) AS monthly_sales
FROM fact_orders f
JOIN dim_date d ON f.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month;

--5. Weekend vs weekday sales
SELECT d.is_weekend, SUM(f.total_amount) AS sales
FROM fact_orders f
JOIN dim_date d ON f.date_id = d.date_id
GROUP BY d.is_weekend;

--6. Average order value by store
SELECT s.store_name, AVG(f.total_amount) AS avg_order_value
FROM fact_orders f
JOIN dim_store s ON f.store_id = s.store_id
GROUP BY s.store_name
ORDER BY avg_order_value DESC;

--7. Most profitable products
SELECT p.product_name, SUM(f.total_amount) AS revenue
FROM fact_orders f
JOIN dim_product p ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY revenue DESC
LIMIT 10;


-- 8. Total quantity sold by product
SELECT p.product_name, SUM(f.quantity) AS total_quantity_sold
FROM fact_orders f
JOIN dim_product p ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_quantity_sold DESC;

--9. Sales by state
SELECT s.state, SUM(f.total_amount) AS total_sales
FROM fact_orders f
JOIN dim_store s ON f.store_id = s.store_id
GROUP BY s.state
ORDER BY total_sales DESC;
-- 10. Gender-wise sales
SELECT f.gender, SUM(f.total_amount) AS total_sales
FROM fact_orders f
GROUP BY f.gender;

-- 11. Top 5 stores by number of orders
SELECT s.store_name, COUNT(f.order_id) AS num_orders
FROM fact_orders f
JOIN dim_store s ON f.store_id = s.store_id
GROUP BY s.store_name
ORDER BY num_orders DESC
LIMIT 5;

--12. Average sales per product category
SELECT p.category, AVG(f.total_amount) AS avg_sales
FROM fact_orders f
JOIN dim_product p ON f.product_id = p.product_id
GROUP BY p.category
ORDER BY avg_sales DESC;










