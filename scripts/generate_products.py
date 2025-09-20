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

def generate_products(n):
    categories = ["Electronics", "Clothing", "Groceries", "Furniture", "Toys"]

    product_ids = set()
    data = []
    for _ in range(n):
        # Ensure unique product IDs (5-digit random integers)
        while True:
            product_id = random.randint(10000, 99999)
            if product_id not in product_ids:
                product_ids.add(product_id)
                break

        data.append({
            "product_id": product_id,
            "product_name": fake.word().capitalize(),
            "category": random.choice(categories),
            "price": round(random.uniform(5, 500), 2),
            "stock_quantity": random.randint(10, 1000)
        })

    df = pd.DataFrame(data)
    file_path = os.path.join(DATA_DIR, "dim_product.csv")
    df.to_csv(file_path, index=False)
    print(f"{file_path} generated with {n} products.")

if __name__ == "__main__":
    print("=== Retail Data Warehouse: Generate Products ===")
    n = get_positive_int("Enter number of products to generate", 200)
    generate_products(n)
