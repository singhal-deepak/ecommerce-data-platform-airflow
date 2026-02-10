import pandas as pd
import random
from datetime import datetime
import uuid
import os

def extract_orders():
    
    records = []

    for _ in range(100):
        record = {
            "order_id": str(uuid.uuid4()),
            "customer_id": random.randint(1000, 1100),
            "product_id": random.randint(200, 300),
            "price": round(random.uniform(10, 500), 2),
            "quantity": random.randint(1, 5),
            "order_timestamp": datetime.utcnow()
        }
        records.append(record)

    df = pd.DataFrame(records)

    os.makedirs("/opt/airflow/data/raw", exist_ok=True)

    file_path = f"/opt/airflow/data/raw/orders_{datetime.utcnow().date()}.csv"
    df.to_csv(file_path, index=False)

    print(f"Orders written to {file_path}")
