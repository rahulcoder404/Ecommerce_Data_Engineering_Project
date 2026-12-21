import os
import pandas as pd

# Bronze Source
bronze_path = "dataset/bronze"

# Silver Destination
silver_path = "dataset/silver"

os.makedirs(silver_path, exist_ok=True)

# Process All Parquet Files
for file in os.listdir(bronze_path):

    if file.endswith(".parquet"):

        file_path = os.path.join(bronze_path, file)

        df = pd.read_parquet(file_path)

        print("\nProcessing:", file)

        # Remove Exact Duplicate Rows
        df = df.drop_duplicates()

        # Convert Date Columns
        date_columns = [
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date",
            "shipping_limit_date",
            "review_creation_date",
            "review_answer_timestamp"
        ]

        for column in date_columns:

            if column in df.columns:

                df[column] = pd.to_datetime(
                    df[column],
                    errors="coerce"
                )

        # Save Clean Data
        output_file = os.path.join(
            silver_path,
            file
        )

        df.to_parquet(
            output_file,
            index=False
        )

        print("Saved:", output_file)

print("\nSilver Layer Completed Successfully!")