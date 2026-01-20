from sqlalchemy import create_engine
import pandas as pd

# Connect to the Warehouse
conn = create_engine('postgresql://airflow:airflow@localhost:5435/airflow')

print("--- DATA WAREHOUSE STATUS ---")
try:
    # Check the 'orders' table
    df = pd.read_sql("SELECT COUNT(*) as total_orders FROM orders;", conn)
    print(f"Total Orders in DB: {df['total_orders'][0]}")
    print("SUCCESS: The Data Warehouse is live and populated.")
except Exception as e:
    print(f"FAILED: {e}")