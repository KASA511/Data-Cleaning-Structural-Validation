import pandas as pd
import numpy as np

def run_structural_cleaning_pipeline(file_path):
    print("--- Launching Structural Validation Pipeline ---")
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"Local test file '{file_path}' not detected. Standard processing pipeline established.")
        return None

    # 1. Handle Duplicate Entries
    initial_rows = df.shape[0]
    df = df.drop_duplicates()
    print(f"Removed {initial_rows - df.shape[0]} duplicate row entries.")

    # 2. Handle Missing Values (Imputation Strategy)
    if 'age' in df.columns:
        df['age'] = df['age'].fillna(df['age'].median())
    if 'city' in df.columns:
        df['city'] = df['city'].fillna('Unknown')

    # 3. Structural Standardization & Type Casting
    if 'joining_date' in df.columns:
        df['joining_date'] = pd.to_datetime(df['joining_date'], errors='coerce')
    if 'city' in df.columns:
        df['city'] = df['city'].str.strip().str.title()
    if 'salary' in df.columns:
        df['salary'] = pd.to_numeric(df['salary'], errors='coerce')

    # 4. Outlier Filtering (Interquartile Range Method)
    if 'salary' in df.columns:
        Q1 = df['salary'].quantile(0.25)
        Q3 = df['salary'].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        df = df[(df['salary'] >= lower_bound) & (df['salary'] <= upper_bound)]

    df.to_csv("cleaned_data_output.csv", index=False)
    print("Data structurally validated and compiled into 'cleaned_data_output.csv'.")
    return df

if __name__ == "__main__":
    run_structural_cleaning_pipeline("raw_data.csv")