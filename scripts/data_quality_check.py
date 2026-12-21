import os
import pandas as pd
import kagglehub

# Download Dataset Location
path = kagglehub.dataset_download(
    "olistbr/brazilian-ecommerce"
)

# Check All CSV Files
for file in os.listdir(path):

    if file.endswith(".csv"):

        file_path = os.path.join(path, file)

        df = pd.read_csv(file_path)

        print("\n================================")
        print("DATASET:", file)
        print("================================")

        # Total Rows and Columns
        print("\nShape:", df.shape)

        # Data Types
        print("\nData Types:")
        print(df.dtypes)

        # Missing Values
        print("\nMissing Values:")
        print(df.isnull().sum())

        # Duplicate Records
        print("\nDuplicate Records:")
        print(df.duplicated().sum())

        # Unique Values
        print("\nUnique Values:")
        print(df.nunique())