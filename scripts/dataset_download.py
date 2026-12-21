import pandas as pd
import os

path = "dataset/raw"

for file in os.listdir(path):

    if file.endswith(".csv"):

        df = pd.read_csv(os.path.join(path, file))

        print("\nFile Name:", file)
        print("Rows:", df.shape[0])
        print("Columns:", df.shape[1])
        print(df.head())