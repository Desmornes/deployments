from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:bcbc1de98fac87c0fb07c2956ffc5bf63c6d7a1a'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/desmornes/kraken-bootstrap@sha256:960d333bbe9c3e744390bfcd4d0abd41ff9e052bf308b4dc22e6d8e2d30cee5c',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
