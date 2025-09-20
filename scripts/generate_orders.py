import pandas as pd
import random
import os
import sys

# Absolute path to project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Data folder
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
os.makedirs(DATA_DIR, exist_ok=True)  # Ensure folder exists

def get_positive_int(prompt, default):
    """Prompt user for a positive integer and validate input."""
    while True:
        user_input = input(f"{prompt} (default {default}): ").strip()
        if not user_input:  # Use default if Enter pressed
            return default
        if user_input.isdigit() and int(user_input) > 0:
            return int(user_input)
        print("Invalid input. Please enter a positive integer.")

def generate_orders(n):
    # Check if required CSVs exist
    required_files = ["dim_customer.csv", "dim_store.csv", "dim_product.csv", "dim_date.csv"]
    for f in required_files:
        path = os.path.join(DATA_DIR, f)
        if not os.path.exists(path):
            print(f"Error: {f} not found in {DATA_DIR}. Please generate it first.")
            sys.exit(1)

    # Load data
    customers = pd.read_csv(os.path.join(DATA_DIR, "dim_customer.csv"))["customer_id"].tolist()
    stores = pd.read_csv(os.path.join(DATA_DIR, "dim_store.csv"))["store_id"].tolist()
    products_df = pd.read_csv(os.path.join(DATA_DIR, "dim_product.csv"))
    products = products_df["product_id"].tolist()
    dates_df = pd.read_csv(os.path.join(DATA_DIR, "dim_date.csv"))
    date_col = "date_id" if "date_id" in dates_df.columns else "DateID"
    dates = dates_df[date_col].tolist()

    genders = ["Male", "Female", "Other"]

    data = []
    for i in range(1, n + 1):
        order_id = i  # Sequential order_id
        customer_id = random.choice(customers)  # Use existing customer IDs
        gender = random.choice(genders)
        store_id = random.choice(stores)
        product_id = random.choice(products)
        date_id = random.choice(dates)
        quantity = random.randint(1, 10)
        price = products_df.set_index("product_id").loc[product_id, "price"]
        total_amount = round(quantity * price, 2)

        data.append({
            "order_id": order_id,
            "customer_id": customer_id,
            "gender": gender,
            "store_id": store_id,
            "product_id": product_id,
            "date_id": date_id,
            "quantity": quantity,
            "unit_price": price,
            "total_amount": total_amount
        })

        if i % 100000 == 0:
            print(f"{i} orders generated...")

    df = pd.DataFrame(data)
    file_path = os.path.join(DATA_DIR, "fact_orders.csv")
    df.to_csv(file_path, index=False)
    print(f"\n{file_path} generated with {n} orders.")

if __name__ == "__main__":
    print("=== Retail Data Warehouse: Generate Orders ===")
    n = get_positive_int("Enter number of orders to generate", 5000)
    generate_orders(n)
