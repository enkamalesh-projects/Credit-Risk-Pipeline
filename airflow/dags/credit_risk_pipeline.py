from datetime import datetime

from airflow import DAG
from airflow.providers.databricks.operators.databricks import (
    DatabricksRunNowOperator,
)


with DAG(
    dag_id="credit_risk_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["credit-risk", "databricks"],
) as dag:

    run_databricks_pipeline = DatabricksRunNowOperator(
        task_id="run_credit_risk_pipeline",
        job_id="{{ var.value.credit_risk_databricks_job_id }}",
    )