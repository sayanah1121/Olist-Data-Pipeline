import os
import sys
import logging
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

# --- LOGGING CONFIGURATION ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

# --- DATABASE CONFIGURATION ---
# Port 5435 is used for the host machine connection to the Docker container
DB_CONNECTION_STR = 'postgresql://airflow:airflow@localhost:5435/airflow'
DATA_PATH = os.path.join("data", "raw")

# Map CSV filenames to database table names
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


def get_db_connection():
    """Establishes and returns a database connection engine."""
    try:
        engine = create_engine(DB_CONNECTION_STR)
        return engine
    except Exception as e:
        logger.error(f"Failed to create database engine: {e}")
        sys.exit(1)


def load_data():
    """Loads data from CSV files into the PostgreSQL database."""
    logger.info("Starting data ingestion process...")

    engine = get_db_connection()

    for filename, table_name in FILES_TO_TABLES.items():
        file_path = os.path.join(DATA_PATH, filename)

        if not os.path.exists(file_path):
            logger.warning(f"File not found: {filename}. Skipping.")
            continue

        try:
            logger.info(f"Processing file: {filename}")

            # Read CSV file
            df = pd.read_csv(file_path)
            row_count = len(df)

            logger.info(
                f"Loading {row_count} rows into table '{table_name}'..."
            )

            # Write to SQL (replace existing table if present)
            df.to_sql(table_name, engine, if_exists='replace', index=False)

            logger.info(f"Successfully loaded table: {table_name}")

        except pd.errors.EmptyDataError:
            logger.error(f"File is empty: {filename}")
        except SQLAlchemyError as e:
            logger.error(f"Database error while loading {table_name}: {e}")
        except Exception as e:
            logger.error(f"Unexpected error processing {filename}: {e}")

    logger.info("Data warehouse ingestion complete.")


if __name__ == "__main__":
    load_data()