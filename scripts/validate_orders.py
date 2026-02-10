import pandas as pd
import os

def validate_orders():

    folder = "/opt/airflow/data/raw"

    files = sorted(os.listdir(folder))
    latest_file = [f for f in files if "orders_" in f][-1]

    df = pd.read_csv(f"{folder}/{latest_file}")

    expected_columns = [
        "order_id",
        "customer_id",
        "product_id",
        "price",
        "quantity",
        "order_timestamp"
    ]

    missing_cols = [c for c in expected_columns if c not in df.columns]

    if missing_cols:
        raise ValueError(f"Missing columns: {missing_cols}")

    if df.isnull().sum().sum() > 0:
        raise ValueError("Null values detected")

    if len(df) == 0:
        raise ValueError("No records found")

    print(f"Validation passed for {latest_file}")
