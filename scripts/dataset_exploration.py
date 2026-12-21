import os
import pandas as pd
import kagglehub

# Dataset Location
path = kagglehub.dataset_download(
    "olistbr/brazilian-ecommerce"
)

# Explore CSV Files
for file in os.listdir(path):

    if file.endswith(".csv"):

        file_path = os.path.join(path, file)

        df = pd.read_csv(file_path)

        print("\n---------------------------")
        print("File Name:", file)
        print("Rows:", df.shape[0])
        print("Columns:", df.shape[1])
        print("Column Names:", df.columns.tolist())
        print("---------------------------")