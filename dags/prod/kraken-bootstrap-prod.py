from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:23f3426970fef3b0568a1bdb083df23991f900c1'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/desmornes/kraken-bootstrap@sha256:d9a9843c1fdc49abb672935611b25bbc9d5a97c2310545cb0c7a6853f3e0d3df',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
