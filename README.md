# 🛒 E-Commerce Data Platform --- Airflow Orchestration Demo

## 📌 Project Overview

This project demonstrates a production-style data engineering pipeline
for an eCommerce platform using **Apache Airflow** for orchestration.

The pipeline simulates ingestion of order data from an external Orders
API and stores raw data for downstream analytics and data lake
processing.

This project is designed to showcase: - Workflow orchestration - Modular
ETL design - Production-style DAG structure - Containerized data
platform setup - Data engineering best practices

------------------------------------------------------------------------

## 🏗️ Architecture

### Data Flow

Fake Orders API → Airflow DAG → Raw Storage (CSV)

### Orchestration

-   Apache Airflow (Dockerized)
-   LocalExecutor
-   Postgres metadata database

------------------------------------------------------------------------

## 🧰 Tech Stack

  Layer              Tool
  ------------------ ------------------------------------------
  Orchestration      Apache Airflow
  Language           Python
  Data Processing    Pandas
  Containerization   Docker
  Metadata DB        Postgres
  Storage            Local File System (Raw Layer Simulation)

------------------------------------------------------------------------

## 📂 Project Structure

ecommerce-data-platform-airflow/

dags/ ecommerce_ingestion_dag.py

scripts/ extract_orders_api.py

data/ raw/

docker/ docker-compose.yaml

README.md requirements.txt

------------------------------------------------------------------------

## 🚀 Pipeline Description

### DAG: ecommerce_orders_ingestion

**Schedule:** Daily\
**Purpose:** Simulates extracting order data from an external API and
storing raw data.

### Current Tasks

-   Extract Orders Data (Simulated API)\
-   Write Raw Orders Data to Storage

------------------------------------------------------------------------

## 📊 Sample Data Schema --- Orders

  Column            Description
  ----------------- --------------------------
  order_id          Unique order identifier
  customer_id       Customer placing order
  product_id        Product purchased
  price             Product price
  quantity          Quantity purchased
  order_timestamp   Order creation timestamp

------------------------------------------------------------------------

## ▶️ How To Run This Project

### 1️⃣ Prerequisites

-   Docker Desktop installed
-   Docker Compose enabled

------------------------------------------------------------------------

### 2️⃣ Clone Repository

git clone `<repo-url>`{=html} cd ecommerce-data-platform-airflow

------------------------------------------------------------------------

### 3️⃣ Start Airflow

docker compose up -d

------------------------------------------------------------------------

### 4️⃣ Open Airflow UI

http://localhost:8080

Default credentials (if prompted): airflow / airflow

------------------------------------------------------------------------

### 5️⃣ Run DAG

-   Enable DAG: ecommerce_orders_ingestion
-   Click Trigger DAG

------------------------------------------------------------------------

### 6️⃣ Verify Output

Check generated files: data/raw/orders_YYYY-MM-DD.csv
