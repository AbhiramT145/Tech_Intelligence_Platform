from datetime import datetime
import json
import urllib.request

from airflow import DAG
from airflow.operators.python import PythonOperator


def check_fastapi_health():
    url = "http://fastapi:8000/health"
    with urllib.request.urlopen(url, timeout=10) as response:
        body = response.read().decode("utf-8")
        print("FastAPI /health response:")
        print(body)

        try:
            data = json.loads(body)
            print("Parsed status:", data.get("status"))
        except json.JSONDecodeError:
            print("Response was not valid JSON.")


with DAG(
    dag_id="fastapi_health_check",
    start_date=datetime(2026, 12, 11),
    schedule="@daily",
    catchup=False,
    tags=["demo", "healthcheck"],
) as dag:
    check_task = PythonOperator(
        task_id="check_fastapi_health",
        python_callable=check_fastapi_health,
    )