from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator

from github_tasks import extract_and_load_github


with DAG(
    dag_id="github_etl_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@hourly",
    catchup=False,
    tags=["github", "etl"],
) as dag:

    extract = PythonOperator(
        task_id="extract_github_data",
        python_callable=extract_and_load_github,
    )

    extract