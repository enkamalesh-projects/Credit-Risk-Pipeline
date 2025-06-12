from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp, input_file_name


spark = SparkSession.builder.getOrCreate()


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

SOURCE_PATH = "/Volumes/credit_risk/raw/generated"
BRONZE_PATH = "/Volumes/credit_risk/bronze"


DATASETS = {
    "customers": "customers.csv",
    "accounts": "accounts.csv",
    "transactions": "transactions.csv",
    "defaults": "defaults.csv",
}


# ---------------------------------------------------------
# Bronze ingestion
# ---------------------------------------------------------

for dataset_name, filename in DATASETS.items():

    source_file = f"{SOURCE_PATH}/{filename}"
    target_table = f"credit_risk.bronze.{dataset_name}"

    print(f"Ingesting: {dataset_name}")

    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(source_file)
    )

    df = (
        df
        .withColumn("_ingested_at", current_timestamp())
        .withColumn("_source_file", input_file_name())
    )

    (
        df.write
        .format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .saveAsTable(target_table)
    )

    print(f"Written: {target_table}")


print("Bronze ingestion completed successfully.")