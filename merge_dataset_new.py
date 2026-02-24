# ==============================
# PATHFINDER AI - DATA MERGING
# Phase 1 - Step 1.2
# Keep ALL columns
# ==============================

import pandas as pd
import numpy as np
import zipfile
import os

# ------------------------------
# 1. Define ZIP file path
# ------------------------------
zip_path = "Dataset 2.zip"
extract_folder = "extracted_data"

# ------------------------------
# 2. Extract ZIP file
# ------------------------------
print("Extracting ZIP file...")

with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(extract_folder)

print("Extraction completed.\n")

# ------------------------------
# 3. Load all CSV files
# ------------------------------
print("Loading CSV files...")

all_files = [file for file in os.listdir(extract_folder) if file.endswith(".csv")]

dataframes = []

for file in all_files:
    file_path = os.path.join(extract_folder, file)
    print(f"Reading: {file}")
    
    df = pd.read_csv(file_path)
    dataframes.append(df)

print(f"\nTotal CSV files loaded: {len(dataframes)}\n")

# ------------------------------
# 4. Standardize Column Names
# ------------------------------
def standardize_columns(df):
    df.columns = df.columns.str.lower().str.strip()

    rename_dict = {
        "title": "job_title",
        "job title": "job_title",
        "position": "job_title",
        "company_name": "company",
        "employer": "company",
        "city": "location",
        "state": "location",
        "salary_range": "salary",
        "pay": "salary",
        "job_description": "description",
        "details": "description",
        "date_posted": "posting_date",
        "posted_date": "posting_date"
    }

    df.rename(columns=rename_dict, inplace=True)
    return df

print("Standardizing column names...\n")

dataframes = [standardize_columns(df) for df in dataframes]

# ------------------------------
# 5. Merge All DataFrames
# ------------------------------
print("Merging datasets...")

master_df = pd.concat(dataframes, ignore_index=True)

print("Shape before duplicate removal:", master_df.shape)

# ------------------------------
# 6. Remove Duplicates
# ------------------------------
master_df.drop_duplicates(inplace=True)

print("Shape after duplicate removal:", master_df.shape)

# ------------------------------
# 7. Ensure Required Columns Exist
# ------------------------------
required_columns = [
    "job_title",
    "company",
    "location",
    "salary",
    "description",
    "posting_date"
]

for col in required_columns:
    if col not in master_df.columns:
        master_df[col] = "unknown"

# ------------------------------
# 8. Handle Missing Values (SAFE VERSION)
# ------------------------------
master_df.fillna({
    "salary": "unknown",
    "location": "unknown"
}, inplace=True)

# Drop rows where description is missing
master_df = master_df.dropna(subset=["description"])

# ------------------------------
# 9. Save Master Dataset
# ------------------------------
output_file = "master_dataset_full.csv"
master_df.to_csv(output_file, index=False)

print("\nMaster dataset saved as:", output_file)
print("Final dataset shape:", master_df.shape)
print("Total columns:", len(master_df.columns))

print("\n DATA MERGING COMPLETED SUCCESSFULLY!")
