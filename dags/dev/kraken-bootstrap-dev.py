from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:06c9bd9481cce025836da7d8f3ff7cc3a6bd4407'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/desmornes/kraken-bootstrap@sha256:122f725b2251bf2883bd608c0009ddeb073ad5b2e25a09a68df6f399237aa1ec',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
