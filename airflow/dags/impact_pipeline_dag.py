from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

import sys
sys.path.append("/opt/airflow/scripts")

from transform import transform_csv
from upload_to_s3 import upload_files_to_s3 
from load_to_snowflake import load_files_to_snowflake

# Default args
default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "start_date": datetime(2025, 8, 27),
    "retries": 1,
}

with DAG("impact_pipeline",
         default_args=default_args,
         schedule=None,
         catchup=False) as dag:

    transform_file = PythonOperator(
        task_id="transform",
        python_callable=transform_csv
    ) 

    upload_task = PythonOperator(
        task_id="upload_to_s3",
        python_callable=upload_files_to_s3
    )

    load_task = PythonOperator(
        task_id="load_to_snowflake",
        python_callable=load_files_to_snowflake
    )

    transform_file >> upload_task >> load_task
