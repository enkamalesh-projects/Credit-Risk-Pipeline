from pathlib import Path

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql.functions import current_timestamp, input_file_name


DATASETS = {
    "customers": "customers.csv",
    "accounts": "accounts.csv",
    "transactions": "transactions.csv",
    "defaults": "defaults.csv",
}


def read_source(
    spark: SparkSession,
    source_path: str,
    filename: str,
) -> DataFrame:
    """Read a source CSV into a Spark DataFrame."""

    path = str(Path(source_path) / filename)

    return (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(path)
    )


def add_bronze_metadata(df: DataFrame) -> DataFrame:
    """Add ingestion and source metadata."""

    return (
        df
        .withColumn("_ingested_at", current_timestamp())
        .withColumn("_source_file", input_file_name())
    )


def ingest_dataset(
    spark: SparkSession,
    source_path: str,
    dataset_name: str,
) -> DataFrame:
    """Read and prepare one dataset for Bronze storage."""

    if dataset_name not in DATASETS:
        raise ValueError(
            f"Unknown dataset: {dataset_name}. "
            f"Expected one of: {list(DATASETS)}"
        )

    df = read_source(
        spark=spark,
        source_path=source_path,
        filename=DATASETS[dataset_name],
    )

    return add_bronze_metadata(df)