import os
import pandas as pd

# Silver Layer Path
silver_path = "dataset/silver"

# Gold Layer Path
gold_path = "dataset/gold"

os.makedirs(gold_path, exist_ok=True)

# Read Silver Tables
orders = pd.read_parquet(
    f"{silver_path}/olist_orders_dataset.parquet"
)

order_items = pd.read_parquet(
    f"{silver_path}/olist_order_items_dataset.parquet"
)

customers = pd.read_parquet(
    f"{silver_path}/olist_customers_dataset.parquet"
)

products = pd.read_parquet(
    f"{silver_path}/olist_products_dataset.parquet"
)

payments = pd.read_parquet(
    f"{silver_path}/olist_order_payments_dataset.parquet"
)

# ==================================
# 1. GOLD SALES TABLE
# ==================================

sales = order_items.merge(
    orders,
    on="order_id",
    how="inner"
)

sales = sales.merge(
    customers,
    on="customer_id",
    how="left"
)

sales = sales.merge(
    products,
    on="product_id",
    how="left"
)

sales.to_parquet(
    f"{gold_path}/gold_sales.parquet",
    index=False
)

print("Gold Sales Table Created!")

# ==================================
# 2. GOLD CUSTOMER TABLE
# ==================================

customer_sales = sales.groupby(
    "customer_unique_id"
).agg(

    total_orders=("order_id", "nunique"),

    total_spent=("price", "sum"),

    average_order_value=("price", "mean")

).reset_index()

customer_sales.to_parquet(
    f"{gold_path}/gold_customer.parquet",
    index=False
)

print("Gold Customer Table Created!")

# ==================================
# 3. GOLD PRODUCT TABLE
# ==================================

product_sales = sales.groupby(
    "product_id"
).agg(

    total_quantity=("order_item_id", "count"),

    total_revenue=("price", "sum")

).reset_index()

product_sales.to_parquet(
    f"{gold_path}/gold_product.parquet",
    index=False
)

print("Gold Product Table Created!")

# ==================================
# 4. GOLD PAYMENT TABLE
# ==================================

payment_summary = payments.groupby(
    "order_id"
).agg(

    total_payment=("payment_value", "sum"),

    payment_count=("payment_sequential", "count")

).reset_index()

payment_summary.to_parquet(
    f"{gold_path}/gold_payment.parquet",
    index=False
)

print("Gold Payment Table Created!")

# ==================================
# 5. GOLD MONTHLY SALES
# ==================================

sales["order_purchase_timestamp"] = pd.to_datetime(
    sales["order_purchase_timestamp"],
    errors="coerce"
)

sales["year_month"] = sales[
    "order_purchase_timestamp"
].dt.to_period("M").astype(str)

monthly_sales = sales.groupby(
    "year_month"
).agg(

    total_orders=("order_id", "nunique"),

    total_revenue=("price", "sum"),

    total_quantity=("order_item_id", "count")

).reset_index()

monthly_sales.to_parquet(
    f"{gold_path}/gold_monthly_sales.parquet",
    index=False
)

print("Gold Monthly Sales Table Created!")

# ==================================
# 6. GOLD STATE SALES
# ==================================

state_sales = sales.groupby(
    "customer_state"
).agg(

    total_orders=("order_id", "nunique"),

    total_revenue=("price", "sum")

).reset_index()

state_sales.to_parquet(
    f"{gold_path}/gold_state_sales.parquet",
    index=False
)

print("Gold State Sales Table Created!")

print("\nGold Layer Completed Successfully!")