import os
import json
from datetime import datetime

def log_ingestion_metadata():

    folder = "/opt/airflow/data/raw"

    files = sorted(os.listdir(folder))
    latest_file = [f for f in files if "orders_" in f][-1]

    file_path = f"{folder}/{latest_file}"

    metadata = {
        "file_name": latest_file,
        "file_size_bytes": os.path.getsize(file_path),
        "row_estimate": sum(1 for _ in open(file_path)) - 1,
        "ingestion_timestamp_utc": str(datetime.utcnow())
    }

    os.makedirs("/opt/airflow/data/metadata", exist_ok=True)

    with open("/opt/airflow/data/metadata/ingestion_log.json", "w") as f:
        json.dump(metadata, f, indent=2)

    print("Metadata logged successfully")
