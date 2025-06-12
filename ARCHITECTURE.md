# Architecture

## Overview

The Credit Risk Platform follows a **Medallion Architecture** using Databricks and Delta Lake, with Airflow handling orchestration and Power BI consuming the Gold layer.

```text
Synthetic Data
      │
      ▼
  Databricks
      │
      ▼
   Bronze
   (Raw)
      │
      ▼
   Silver
(Clean + DQ)
      │
      ▼
    Gold
(Risk Features)
      │
      ▼
  Power BI
```

## Components

| Component | Responsibility |
|---|---|
| Synthetic Data | Customer, account, transaction and default data |
| Databricks | Spark-based data processing |
| Bronze | Raw data ingestion |
| Silver | Cleaning, validation and transformation |
| Gold | Risk features and analytics datasets |
| Delta Lake | Reliable table storage |
| Airflow | Pipeline orchestration and scheduling |
| Power BI | Reporting and visualization |

## Pipeline

```text
Source
  ↓
Bronze
  ↓
Data Quality
  ↓
Silver
  ↓
Feature Engineering
  ↓
Gold
  ↓
Power BI
```

Airflow orchestrates the Databricks jobs and manages dependencies, retries, and failures.

## Engineering Focus

The project will demonstrate:

- Data quality
- Incremental processing
- SCD Type 2
- Late-arriving data
- Spark optimization
- Pipeline reliability
- Analytics-ready data modelling

The pipeline will be optimized **after the baseline implementation is complete and measured**.