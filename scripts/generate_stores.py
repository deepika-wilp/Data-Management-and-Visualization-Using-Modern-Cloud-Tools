import pandas as pd
from faker import Faker
import random
import os
import sys

# Absolute path to project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Data folder
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
os.makedirs(DATA_DIR, exist_ok=True)  # Ensure folder exists

fake = Faker()

def get_positive_int(prompt, default):
    """Prompt user for a positive integer and validate input."""
    while True:
        user_input = input(f"{prompt} (default {default}): ").strip()
        if not user_input:  # Use default if Enter pressed
            return default
        if user_input.isdigit() and int(user_input) > 0:
            return int(user_input)
        print("Invalid input. Please enter a positive integer.")

def generate_stores(n):
    store_ids = set()
    data = []

    for _ in range(n):
        # Ensure unique store IDs (4-digit integers)
        while True:
            store_id = random.randint(1000, 9999)
            if store_id not in store_ids:
                store_ids.add(store_id)
                break

        data.append({
            "store_id": store_id,
            "store_name": fake.company(),
            "store_type": fake.random_element(elements=("Retail", "Outlet", "Online")),
            "city": fake.city(),
            "state": fake.state(),
            "country": fake.country(),
            "manager": fake.name()
        })

    df = pd.DataFrame(data)
    file_path = os.path.join(DATA_DIR, "dim_store.csv")
    df.to_csv(file_path, index=False)
    print(f"{file_path} generated with {n} stores.")

if __name__ == "__main__":
    print("=== Retail Data Warehouse: Generate Stores ===")
    n = get_positive_int("Enter number of stores to generate", 50)
    generate_stores(n)
