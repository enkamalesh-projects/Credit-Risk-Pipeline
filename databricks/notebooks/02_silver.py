from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date


spark = SparkSession.builder.getOrCreate()


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

BRONZE_SCHEMA = "credit_risk.bronze"
SILVER_SCHEMA = "credit_risk.silver"


DATASETS = [
    "customers",
    "accounts",
    "transactions",
    "defaults",
]


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def write_silver(df, dataset_name):
    target_table = f"{SILVER_SCHEMA}.{dataset_name}"

    (
        df.write
        .format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .saveAsTable(target_table)
    )

    print(f"Written: {target_table}")


# ---------------------------------------------------------
# Customers
# ---------------------------------------------------------

customers = spark.table(
    f"{BRONZE_SCHEMA}.customers"
)

customers = (
    customers
    .withColumn("date_of_birth", to_date("date_of_birth"))
    .withColumn("open_date", to_date("open_date"))
    .withColumn(
        "annual_income",
        col("annual_income").cast("double"),
    )
    .filter(col("customer_id").isNotNull())
    .filter(col("annual_income") > 0)
    .dropDuplicates(["customer_id"])
)

write_silver(customers, "customers")


# ---------------------------------------------------------
# Accounts
# ---------------------------------------------------------

accounts = spark.table(
    f"{BRONZE_SCHEMA}.accounts"
)

accounts = (
    accounts
    .withColumn("opened_date", to_date("opened_date"))
    .withColumn(
        "balance",
        col("balance").cast("double"),
    )
    .withColumn(
        "credit_limit",
        col("credit_limit").cast("double"),
    )
    .filter(col("account_id").isNotNull())
    .filter(col("customer_id").isNotNull())
    .filter(col("balance") >= 0)
    .filter(col("credit_limit") > 0)
    .dropDuplicates(["account_id"])
)

write_silver(accounts, "accounts")


# ---------------------------------------------------------
# Transactions
# ---------------------------------------------------------

transactions = spark.table(
    f"{BRONZE_SCHEMA}.transactions"
)

transactions = (
    transactions
    .withColumn(
        "transaction_date",
        to_date("transaction_date"),
    )
    .withColumn(
        "amount",
        col("amount").cast("double"),
    )
    .filter(col("transaction_id").isNotNull())
    .filter(col("account_id").isNotNull())
    .filter(col("amount") > 0)
    .dropDuplicates(["transaction_id"])
)

write_silver(transactions, "transactions")


# ---------------------------------------------------------
# Defaults
# ---------------------------------------------------------

defaults = spark.table(
    f"{BRONZE_SCHEMA}.defaults"
)

defaults = (
    defaults
    .withColumn(
        "default_date",
        to_date("default_date"),
    )
    .withColumn(
        "default_amount",
        col("default_amount").cast("double"),
    )
    .withColumn(
        "recovery_amount",
        col("recovery_amount").cast("double"),
    )
    .filter(col("account_id").isNotNull())
    .filter(col("default_amount") > 0)
    .filter(col("recovery_amount") >= 0)
    .dropDuplicates(["account_id", "default_date"])
)

write_silver(defaults, "defaults")


print("Silver transformation completed successfully.")