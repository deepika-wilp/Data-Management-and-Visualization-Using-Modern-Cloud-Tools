import pandas as pd
from datetime import datetime, timedelta
import os
import sys

# Absolute path to project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Data folder
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
os.makedirs(DATA_DIR, exist_ok=True)  # Ensure folder exists


def get_date(prompt, default):
    """Prompt user for a date in YYYY-MM-DD format and validate it."""
    while True:
        date_str = input(f"{prompt} (default {default}): ") or default
        try:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            return date_obj
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")


def generate_dates(start_date="2024-01-01", end_date="2025-12-31"):
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")

    if start > end:
        print("Error: Start date cannot be after end date.")
        sys.exit(1)

    # Generate full date range
    date_range = pd.date_range(start=start, end=end)

    # Build dataframe
    df = pd.DataFrame({
        "DateID": date_range.strftime("%Y%m%d").astype(int),
        "Date": date_range.strftime("%Y-%m-%d"),
        "DayOfWeek": date_range.dayofweek,          # 0=Mon, 6=Sun
        "Month": date_range.month,
        "Quarter": date_range.quarter,
        "Year": date_range.year,
        "IsWeekend": date_range.dayofweek.isin([5, 6])  # Sat=5, Sun=6
    })

    # Reorder: DateID as the first column
    cols = ["DateID"] + [col for col in df.columns if col != "DateID"]
    df = df[cols]

    # Save to CSV
    file_path = os.path.join(DATA_DIR, "dim_date.csv")
    df.to_csv(file_path, index=False)
    print(f"{file_path} generated with {len(df)} dates.")


if __name__ == "__main__":
    print("=== Retail Data Warehouse: Generate Dates ===")
    start_date_obj = get_date("Enter start date", "2024-01-01")
    end_date_obj = get_date("Enter end date", "2025-12-31")

    generate_dates(
        start_date_obj.strftime("%Y-%m-%d"),
        end_date_obj.strftime("%Y-%m-%d")
    )
