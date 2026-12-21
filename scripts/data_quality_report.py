import os
import pandas as pd
import kagglehub

# Download Dataset
path = kagglehub.dataset_download(
    "olistbr/brazilian-ecommerce"
)

# Store Quality Reports
quality_reports = []

for file in os.listdir(path):

    if file.endswith(".csv"):

        file_path = os.path.join(path, file)

        df = pd.read_csv(file_path)

        total_rows = len(df)

        for column in df.columns:

            missing_values = df[column].isnull().sum()

            duplicate_rows = df.duplicated().sum()

            missing_percentage = (
                missing_values / total_rows
            ) * 100

            quality_reports.append({

                "Dataset": file,
                "Column": column,
                "Total_Rows": total_rows,
                "Missing_Values": missing_values,
                "Missing_Percentage": round(
                    missing_percentage, 2
                ),
                "Duplicate_Rows": duplicate_rows

            })

# Convert into DataFrame
report_df = pd.DataFrame(quality_reports)

# Create Output Folder
os.makedirs("output", exist_ok=True)

# Save CSV Report
report_df.to_csv(
    "output/data_quality_report.csv",
    index=False
)

print("Data Quality Report Generated Successfully!")
print(report_df)