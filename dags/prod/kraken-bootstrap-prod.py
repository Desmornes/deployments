from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:064cedf9236c4411c18bd3b7844e03a2aa76128b'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/desmornes/kraken-bootstrap@sha256:c705ac52d3862eff83f79d028116a7dea85f3cffbfa52d3fc2a2d8b4e4bf9763',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
