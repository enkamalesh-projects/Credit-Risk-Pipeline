# Databricks

Databricks is the processing and storage layer of the Credit Risk Pipeline.

## Medallion Architecture

The pipeline follows the Bronze → Silver → Gold pattern.

```text
Source CSV
   │
   ▼
Bronze
   │
   ▼
Silver
   │
   ▼
Gold
```

### Bronze

Raw source data is ingested with minimal transformation.

Notebook:

```text
notebooks/01_bronze.py
```

### Silver

Silver applies cleaning, standardisation, joins, and data-quality rules.

Notebook:

```text
notebooks/02_silver.py
```

### Gold

Gold creates customer-level analytical features used for credit-risk reporting.

Notebook:

```text
notebooks/03_gold.py
```

## Storage

The pipeline uses Delta Lake tables for the Databricks processing layers.

Example logical layers:

```text
credit_risk.bronze.*
credit_risk.silver.*
credit_risk.gold.*
```

## Job

The Databricks workflow definition is maintained in:

```text
jobs/credit_risk_job.yaml
```

The job is designed to execute the Bronze, Silver, and Gold stages in order.

## Deployment Status

The Databricks implementation is currently maintained in source control.

Databricks deployment and production execution will be configured separately.