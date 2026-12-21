import os
import pandas as pd

# Silver Folder
silver_path = "dataset/silver"

print("SILVER LAYER VALIDATION")

for file in os.listdir(silver_path):

    if file.endswith(".parquet"):

        file_path = os.path.join(silver_path, file)

        df = pd.read_parquet(file_path)

        print("\n================================")
        print("Dataset:", file)
        print("================================")

        # Total Records
        print("Total Rows:", len(df))

        # Total Columns
        print("Total Columns:", len(df.columns))

        # Missing Values
        print("\nMissing Values:")
        print(df.isnull().sum())

        # Duplicate Records
        print("\nDuplicate Records:", df.duplicated().sum())

        # Data Types
        print("\nData Types:")
        print(df.dtypes)

print("\nSilver Validation Completed!")