# 🇧🇷 Olist E-Commerce Data Pipeline

A comprehensive End-to-End Data Engineering project that ingests, models, and stores over 100k+ Brazilian E-Commerce records into a Data Warehouse. The solution uses **Docker** for containerization, **Apache Airflow** for orchestration, and **Metabase** for business intelligence.

## 🏗️ Architecture
The pipeline follows a modern ELT (Extract, Load, Transform) pattern:
1.  **Ingestion:** Python scripts extract raw CSV data using `pandas`.
2.  **Storage:** Data is loaded into a **PostgreSQL** Data Warehouse.
3.  **Orchestration:** **Apache Airflow** schedules and monitors the data loads.
4.  **Visualization:** **Metabase** connects to the warehouse to track KPIs like *Total Sales*, *Delivery Delays*, and *Top Categories*.

## 🛠️ Tech Stack
- **Language:** Python 3.12 (Pandas, SQLAlchemy)
- **Containerization:** Docker & Docker Compose
- **Orchestration:** Apache Airflow 2.9
- **Data Warehouse:** PostgreSQL 13
- **Visualization:** Metabase
- **Version Control:** Git

## 📂 Project Structure
```text
Olist-DW-Fixed/
├── dags/                  # Airflow DAGs (Workflow definitions)
│   └── olist_etl_dag.py   # Main ETL pipeline script
├── data/                  # Raw Data (Not tracked in Git)
├── docker-compose.yml     # Infrastructure as Code
├── Dockerfile             # Custom Airflow image build
├── load_data.py           # Standalone ingestion script
└── README.md              # Project documentation

🚀 How to Run Locally
Prerequisites
Docker Desktop installed and running.

Python 3.x installed.

Steps
Clone the Repository

Bash
git clone [https://github.com/sayanah1121/Olist-Data-Pipeline.git](https://github.com/sayanah1121/Olist-Data-Pipeline.git)

cd Olist-Data-Pipeline
Setup Data

Download the Olist Brazilian E-Commerce Dataset from Kaggle.

Place the 9 CSV files into the data/raw/ folder.

Launch Infrastructure

Bash
docker-compose up -d --build
Access Services

Airflow UI: http://localhost:8080 (User/Pass: admin/admin)

Metabase UI: http://localhost:3000

Trigger Pipeline

Login to Airflow.

Toggle the olist_etl_pipeline DAG to ON.

Click the "Trigger" (Play) button to start the ingestion.

📊 Data Schema
The Data Warehouse contains the following core tables:

orders: The central fact table containing transaction statuses and timestamps.

order_items: Granular details (price, freight) for each item in an order.

customers: Demographics and location data.

products: Metadata including category and dimensions.

payments: Payment methods (credit card, boleto, voucher) and installments.

📈 Future Improvements
Implement dbt (data build tool) for data transformation and modeling inside the warehouse.

Add data quality checks using Great Expectations.

Deploy to the cloud (AWS/GCP).