# data_validation.py
import pandas as pd
import os

def validate_csv(file_path):
    if not os.path.exists(file_path):
        return False, f"{file_path} does not exist."
    
    df = pd.read_csv(file_path)
    nulls = df.isnull().sum().sum()
    rows = len(df)
    return True, f"{file_path} loaded successfully. Rows: {rows}, Nulls: {nulls}"
