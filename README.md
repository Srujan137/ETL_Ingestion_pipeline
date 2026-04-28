# 🚀 Data Ingestion Pipeline (API → S3 → Snowflake)

## 📌 Overview

This project implements a scalable data ingestion pipeline that extracts data from external APIs, stages it in AWS S3, and loads it into Snowflake for downstream analytics. The pipeline is orchestrated using Apache Airflow to ensure reliability, scheduling, and monitoring.

---

## 🏗️ Architecture

API → Airflow → S3 (Raw Layer) → Snowflake (Raw Tables)

---

## ⚙️ Tech Stack

* **Python** – API extraction & transformation
* **Apache Airflow** – Workflow orchestration
* **AWS S3** – Data lake (raw storage)
* **Snowflake** – Cloud data warehouse
* **SQL** – Data loading & transformations

---

## 🔄 Pipeline Flow

1. **Data Extraction**

   * Fetch data from REST APIs using Python
   * Supports pagination & batching for large datasets

2. **Data Staging (S3)**

   * Store data in S3 as JSON/CSV/Parquet
   * Organized by date partitions for scalability

3. **Data Loading (Snowflake)**

   * Use `COPY INTO` for high-performance bulk loading
   * Data lands in raw/staging tables

4. **Orchestration (Airflow DAG)**

   * Scheduled DAGs manage the pipeline
   * Handles retries, logging, and failure alerts

---

## 📂 Project Structure

```
.
├── dags/                # Airflow DAG definitions
├── scripts/             # API extraction scripts
├── utils/               # Helper functions
├── configs/             # Config files (API, AWS, Snowflake)
└── requirements.txt
```

---

## 🔑 Key Features

* Scalable ingestion using batching & S3 staging
* Fault-tolerant Airflow workflows with retries
* Parallel data loading into Snowflake
* Modular & reusable pipeline design

---

## 📊 Use Case

Designed for ingesting large-scale IoT/operational datasets (10M+ records) to support analytics, monitoring, and machine learning workflows.

---

## 🚀 Future Improvements

* Integrate **Snowpipe** for near real-time ingestion
* Add **data validation checks** (Great Expectations)
* Implement **schema evolution handling**

---

Srujan Thaduvai
