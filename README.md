# Credit Risk Data Engineering Platform

> **An end-to-end credit-risk data platform that transforms customer financial activity into analytics-ready risk features using Databricks, Delta Lake, Airflow, and Power BI.**

## 🚀 What is this?

I built this project to explore a practical question:

**How can a modern data platform reliably transform large-scale customer and financial activity into trustworthy credit-risk insights?**

The platform simulates a financial data environment where **customer, account, transaction, and default data** flow through a **Databricks medallion architecture**, with **Apache Airflow** orchestrating the pipeline and **Power BI** consuming the final analytics layer.

```text
Synthetic Data
      ↓
  Databricks
      ↓
   ┌─────────┐
   │ Bronze  │
   │  Delta  │
   └────┬────┘
        ↓
   ┌─────────┐
   │ Silver  │
   │ Clean + │
   │   DQ    │
   └────┬────┘
        ↓
   ┌─────────┐
   │  Gold   │
   │  Risk   │
   │Features │
   └────┬────┘
        ↓
    Power BI

   Apache Airflow
        ↓
   Orchestration
```

## 🧠 Data Engineering

The platform demonstrates:

| Layer | Role |
|---|---|
| Bronze | Ingest raw source data into Delta Lake |
| Silver | Clean, validate, deduplicate, and standardize data |
| Gold | Build customer-level risk features and analytics datasets |
| Airflow | Orchestrate pipeline execution and dependencies |
| Power BI | Visualize portfolio and customer risk insights |

The pipeline is designed around a **Medallion Architecture** with clear boundaries between ingestion, transformation, and analytics.

## ⚡ Data Quality & Reliability

The system is designed to handle:

- Duplicate records
- Invalid financial values
- Schema inconsistencies
- Referential integrity violations
- Late-arriving data
- Incremental processing
- Slowly Changing Dimensions
- Pipeline task failures
- Data-quality validation failures

Quality checks are treated as pipeline gates rather than post-processing reports.

## 📊 Risk Features

The Gold layer will generate analytics-ready features such as:

- Transaction frequency
- Average transaction amount
- Failed transaction rate
- Account balance
- Credit utilization
- Default history
- Recovery behaviour
- Account tenure
- Customer financial activity

These features are combined into a **simulated credit-risk score** for portfolio analysis.

> This is not a real credit bureau score and is not intended for real lending or financial decisions.

## 🛠️ Tech Stack

**Python · Apache Spark · Databricks · Delta Lake · Apache Airflow · Power BI · Pytest · Git/GitHub**

The platform is designed around **Databricks as the data-processing environment**, with Airflow providing orchestration and Power BI providing the analytics layer.

## 📂 Documentation

- [Architecture](ARCHITECTURE.md)
- [Data Dictionary](docs/data_dictionary.md)
- [Data Quality](docs/data_quality.md)
- [Databricks](databricks/README.md)
- [Airflow](airflow/README.md)
- [Power BI](powerbi/README.md)

## 🎯 Goal

This project is about more than moving CSV files through Spark.

It explores how **data quality, distributed processing, reliable storage, incremental data engineering, orchestration, and analytics** can work together to build a production-style credit-risk data platform.

The pipeline will be developed and benchmarked incrementally, with optimization based on measured performance rather than assumptions.

**Built as a Data Engineering Portfolio Project**