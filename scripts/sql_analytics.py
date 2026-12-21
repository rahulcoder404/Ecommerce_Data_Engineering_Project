import duckdb

# Connect Database
con = duckdb.connect("ecommerce.db")

# Register Gold Tables
con.execute("""
CREATE OR REPLACE VIEW gold_sales AS
SELECT * FROM 'dataset/gold/gold_sales.parquet'
""")

con.execute("""
CREATE OR REPLACE VIEW gold_customer AS
SELECT * FROM 'dataset/gold/gold_customer.parquet'
""")

con.execute("""
CREATE OR REPLACE VIEW gold_product AS
SELECT * FROM 'dataset/gold/gold_product.parquet'
""")

con.execute("""
CREATE OR REPLACE VIEW gold_monthly_sales AS
SELECT * FROM 'dataset/gold/gold_monthly_sales.parquet'
""")

con.execute("""
CREATE OR REPLACE VIEW gold_state_sales AS
SELECT * FROM 'dataset/gold/gold_state_sales.parquet'
""")

# 1. Total Revenue
print("\n1. TOTAL REVENUE")

print(con.execute("""
SELECT SUM(price) AS total_revenue
FROM gold_sales
""").df())

# 2. Total Orders
print("\n2. TOTAL ORDERS")

print(con.execute("""
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM gold_sales
""").df())

# 3. Top 10 Products
print("\n3. TOP 10 PRODUCTS")

print(con.execute("""
SELECT
    product_id,
    total_quantity,
    total_revenue
FROM gold_product
ORDER BY total_revenue DESC
LIMIT 10
""").df())

# 4. Top 10 States
print("\n4. TOP 10 STATES")

print(con.execute("""
SELECT
    customer_state,
    total_orders,
    total_revenue
FROM gold_state_sales
ORDER BY total_revenue DESC
LIMIT 10
""").df())

# 5. Monthly Revenue
print("\n5. MONTHLY REVENUE")

print(con.execute("""
SELECT *
FROM gold_monthly_sales
ORDER BY year_month
""").df())

con.close()