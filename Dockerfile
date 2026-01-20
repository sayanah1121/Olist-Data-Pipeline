FROM apache/airflow:2.9.1
USER root
# Install system updates if needed
RUN apt-get update \
  && apt-get install -y --no-install-recommends \
         build-essential \
  && apt-get autoremove -yqq --purge \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*
USER airflow
# Install the libraries we need
RUN pip install --no-cache-dir pandas sqlalchemy psycopg2-binary