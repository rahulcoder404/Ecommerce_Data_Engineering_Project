import os
import shutil
import kagglehub

# Download Dataset
source_path = kagglehub.dataset_download(
    "olistbr/brazilian-ecommerce"
)

# Destination Folder
destination_path = "dataset/raw"

# Create Folder
os.makedirs(destination_path, exist_ok=True)

# Copy Dataset Files
for file in os.listdir(source_path):

    if file.endswith(".csv"):

        source_file = os.path.join(source_path, file)

        destination_file = os.path.join(
            destination_path, file
        )

        shutil.copy2(source_file, destination_file)

        print(f"Copied: {file}")

print("\nData Ingestion Completed Successfully!")