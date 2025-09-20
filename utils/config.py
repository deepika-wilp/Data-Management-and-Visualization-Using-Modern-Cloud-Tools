# config.py
import os

# Snowflake credentials
SNOWFLAKE_USER = os.getenv("SNOWFLAKE_USER", "your_user")
SNOWFLAKE_PASSWORD = os.getenv("SNOWFLAKE_PASSWORD", "your_password")
SNOWFLAKE_ACCOUNT = os.getenv("SNOWFLAKE_ACCOUNT", "your_account")
SNOWFLAKE_DATABASE = "RETAIL_DB"
SNOWFLAKE_SCHEMA = "PUBLIC"
SNOWFLAKE_WAREHOUSE = "COMPUTE_WH"

# Data paths
DATA_DIR = os.path.join(os.getcwd(), "data")
