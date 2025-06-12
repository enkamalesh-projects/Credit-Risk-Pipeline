# Airflow

Apache Airflow is the orchestration layer of the Credit Risk Pipeline.

## Role

Airflow coordinates the execution of the Databricks workflow and provides scheduling, dependency management, monitoring, and failure handling.

## DAG

The main DAG is:

```text
airflow/dags/credit_risk_pipeline.py
```

Pipeline flow:

```text
Start
  │
  ▼
Trigger Databricks Job
  │
  ▼
Bronze
  │
  ▼
Silver
  │
  ▼
Gold
  │
  ▼
End
```

## Responsibilities

- Schedule pipeline execution
- Trigger the Databricks job
- Monitor job completion
- Handle task failures
- Provide execution history and logs

Airflow does not perform the Spark transformations directly. The data processing runs in Databricks.

## Deployment

The DAG is designed for deployment to an Airflow environment after the Databricks job has been configured.

Databricks connection details and credentials should be stored using Airflow connections or secrets rather than committed to Git.