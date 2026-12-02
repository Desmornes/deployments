from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:35bfc984288f4e998b5e83e9cdf8dfe4dcef1d9a'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/desmornes/kraken-bootstrap:35bfc984288f4e998b5e83e9cdf8dfe4dcef1d9a',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
