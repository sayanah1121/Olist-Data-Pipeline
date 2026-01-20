from airflow import DAG
from airflow.operators.python import PythonOperator
# ...existing code...hon import PythonOperator
from datetime import datetime
import pandas as pd
from sqlalchemy import create_engine
import os
import logging

# --- CONFIGURATION (DOCKER INTERNAL) ---
# Inside Docker, we talk to the database service named 'postgres' on port 5432
DB_CONNECTION_STR = 'postgresql://airflow:airflow@postgres:5432/airflow'
# In docker-compose, we mapped ./data to /data
DATA_PATH = "/data/raw"

# Map CSV filenames to Table Names
FILES_TO_TABLES = {
    "olist_customers_dataset.csv": "customers",
    "olist_geolocation_dataset.csv": "geolocation",
    "olist_order_items_dataset.csv": "order_items",
    "olist_order_payments_dataset.csv": "order_payments",
    "olist_order_reviews_dataset.csv": "order_reviews",
    "olist_orders_dataset.csv": "orders",
    "olist_products_dataset.csv": "products",
    "olist_sellers_dataset.csv": "sellers",
    "product_category_name_translation.csv": "category_translation"
}

def ingest_data_to_postgres():
    """Reads CSVs from /data/raw and loads them into Postgres."""
   
    # Create the engine inside the function (best practice for Airflow)
    engine = create_engine(DB_CONNECTION_STR)
    
    logging.info("Starting Data Ingestion via Airflow...")

    for filename, table_name in FILES_TO_TABLES.items():
        file_path = os.path.join(DATA_PATH, filename)
        
        if not os.path.exists(file_path):
            logging.warning(f"File not found: {file_path} (Skipping)")
            continue
            
        try:
            logging.info(f"Reading {filename}...")
            df = pd.read_csv(file_path)
            
            logging.info(
                f"Loading {len(df)} rows into table '{table_name}'..."
            )
            df.to_sql(table_name, engine, if_exists='replace', index=False)
            
            logging.info(f"Table '{table_name}' loaded successfully!")
            
        except Exception as e:
            logging.error(f"Error loading {filename}: {e}")
            raise e # Fail the task so Airflow knows something went wrong

# --- DEFINE THE DAG ---
default_args = {
    'owner': 'airflow',
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
}

with DAG(
    'olist_etl_pipeline',          # The name you see in the UI
    default_args=default_args,
    schedule_interval='@daily',    # Run once a day
    catchup=False,                 # Don't run for past dates
    description='ETL pipeline to load Olist E-commerce data'
) as dag:

    ingest_task = PythonOperator(
        task_id='ingest_tables',
        python_callable=ingest_data_to_postgres
    )

    ingest_task