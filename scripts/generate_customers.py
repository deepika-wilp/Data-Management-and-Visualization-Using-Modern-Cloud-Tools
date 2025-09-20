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

def generate_customers(n):
    data = []
    generated_ids = set()

    for _ in range(n):
        # Generate unique integer customer_id
        while True:
            customer_id = random.randint(100000, 999999)
            if customer_id not in generated_ids:
                generated_ids.add(customer_id)
                break

        gender = random.choice(["Male", "Female", "Other"])
        first_name = fake.first_name_male() if gender == "Male" else \
                     fake.first_name_female() if gender == "Female" else \
                     fake.first_name()
        last_name = fake.last_name()

        data.append({
            "customer_id": customer_id,
            "first_name": first_name,
            "last_name": last_name,
            "gender": gender,
            "email": fake.email(),
            "phone": fake.phone_number(),
            "address": fake.address(),
            "city": fake.city(),
            "state": fake.state(),
            "zip_code": fake.zipcode(),
            "country": fake.country()
        })

    df = pd.DataFrame(data)
    file_path = os.path.join(DATA_DIR, "dim_customer.csv")
    df.to_csv(file_path, index=False)
    print(f"{file_path} generated with {n} customers.")

if __name__ == "__main__":
    print("=== Retail Data Warehouse: Generate Customers ===")
    n = get_positive_int("Enter number of customers to generate", 1000)
    generate_customers(n)
