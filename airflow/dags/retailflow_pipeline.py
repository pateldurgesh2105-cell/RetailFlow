from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "retailflow",
    "retries": 2,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="retailflow_etl_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    tags=["data-engineering", "etl"],
) as dag:
    extract = BashOperator(
        task_id="extract_and_generate",
        bash_command="python /opt/airflow/src/generate_data.py",
    )
    validate_transform_load = BashOperator(
        task_id="validate_transform_load",
        bash_command="cd /opt/airflow && python src/pipeline.py",
    )
    quality_check = BashOperator(
        task_id="data_quality_check",
        bash_command="test -f /opt/airflow/data/processed/rejected_orders.csv",
    )

    extract >> validate_transform_load >> quality_check
