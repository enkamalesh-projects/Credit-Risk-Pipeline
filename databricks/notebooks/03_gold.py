from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    avg,
    coalesce,
    col,
    count,
    countDistinct,
    lit,
    sum,
    when,
)


spark = SparkSession.builder.getOrCreate()


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

SILVER_SCHEMA = "credit_risk.silver"
GOLD_SCHEMA = "credit_risk.gold"


# ---------------------------------------------------------
# Read Silver
# ---------------------------------------------------------

customers = spark.table(
    f"{SILVER_SCHEMA}.customers"
)

accounts = spark.table(
    f"{SILVER_SCHEMA}.accounts"
)

transactions = spark.table(
    f"{SILVER_SCHEMA}.transactions"
)

defaults = spark.table(
    f"{SILVER_SCHEMA}.defaults"
)


# ---------------------------------------------------------
# Transaction features
# ---------------------------------------------------------

transaction_features = (
    transactions
    .groupBy("account_id")
    .agg(
        count("transaction_id").alias(
            "transaction_count"
        ),
        countDistinct("transaction_date").alias(
            "active_transaction_days"
        ),
        sum("amount").alias(
            "total_transaction_amount"
        ),
        avg("amount").alias(
            "average_transaction_amount"
        ),
        sum(
            when(
                col("status") == "FAILED",
                1,
            ).otherwise(0)
        ).alias(
            "failed_transaction_count"
        ),
    )
    .withColumn(
        "failed_transaction_rate",
        when(
            col("transaction_count") > 0,
            col("failed_transaction_count")
            / col("transaction_count"),
        ).otherwise(0.0),
    )
)


# ---------------------------------------------------------
# Default features
# ---------------------------------------------------------

default_features = (
    defaults
    .groupBy("account_id")
    .agg(
        count("*").alias("default_count"),
        sum("default_amount").alias(
            "total_default_amount"
        ),
        sum("recovery_amount").alias(
            "total_recovery_amount"
        ),
    )
)


# ---------------------------------------------------------
# Account features
# ---------------------------------------------------------

account_features = (
    accounts
    .join(
        transaction_features,
        on="account_id",
        how="left",
    )
    .join(
        default_features,
        on="account_id",
        how="left",
    )
)


# ---------------------------------------------------------
# Handle accounts with no activity/defaults
# ---------------------------------------------------------

account_features = (
    account_features
    .withColumn(
        "transaction_count",
        coalesce(
            col("transaction_count"),
            lit(0),
        ),
    )
    .withColumn(
        "active_transaction_days",
        coalesce(
            col("active_transaction_days"),
            lit(0),
        ),
    )
    .withColumn(
        "total_transaction_amount",
        coalesce(
            col("total_transaction_amount"),
            lit(0.0),
        ),
    )
    .withColumn(
        "average_transaction_amount",
        coalesce(
            col("average_transaction_amount"),
            lit(0.0),
        ),
    )
    .withColumn(
        "failed_transaction_count",
        coalesce(
            col("failed_transaction_count"),
            lit(0),
        ),
    )
    .withColumn(
        "failed_transaction_rate",
        coalesce(
            col("failed_transaction_rate"),
            lit(0.0),
        ),
    )
    .withColumn(
        "default_count",
        coalesce(
            col("default_count"),
            lit(0),
        ),
    )
    .withColumn(
        "total_default_amount",
        coalesce(
            col("total_default_amount"),
            lit(0.0),
        ),
    )
    .withColumn(
        "total_recovery_amount",
        coalesce(
            col("total_recovery_amount"),
            lit(0.0),
        ),
    )
)


# ---------------------------------------------------------
# Credit utilization
# ---------------------------------------------------------

account_features = account_features.withColumn(
    "credit_utilization",
    when(
        col("credit_limit") > 0,
        col("balance") / col("credit_limit"),
    ).otherwise(0.0),
)


# ---------------------------------------------------------
# Customer-level aggregation
# ---------------------------------------------------------

customer_risk_features = (
    customers
    .join(
        account_features,
        on="customer_id",
        how="left",
    )
)


# ---------------------------------------------------------
# Write Gold table
# ---------------------------------------------------------

(
    customer_risk_features.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable(
        f"{GOLD_SCHEMA}.customer_risk_features"
    )
)


print(
    "Gold customer risk features created successfully."
)