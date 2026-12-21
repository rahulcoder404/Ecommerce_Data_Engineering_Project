import os
import pandas as pd

# Source Folder
raw_path = "dataset/raw"

# Destination Folder
bronze_path = "dataset/bronze"

# Create Bronze Folder
os.makedirs(bronze_path, exist_ok=True)

# Read and Store Raw Data
for file in os.listdir(raw_path):

    if file.endswith(".csv"):

        file_path = os.path.join(raw_path, file)

        df = pd.read_csv(file_path)

        # Save Data in Bronze Layer
        output_file = os.path.join(
            bronze_path,
            file.replace(".csv", ".parquet")
        )

        df.to_parquet(output_file, index=False)

        print("Bronze Layer Created:", file)

print("\nBronze Layer Completed Successfully!")