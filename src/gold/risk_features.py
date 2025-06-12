from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    avg,
    coalesce,
    count,
    countDistinct,
    lit,
    sum,
    when,
)


def build_transaction_features(
    transactions: DataFrame,
) -> DataFrame:
    """Build customer-level transaction features."""

    return (
        transactions
        .groupBy("account_id")
        .agg(
            count("transaction_id").alias("transaction_count"),
            countDistinct("transaction_date").alias(
                "active_transaction_days"
            ),
            sum("amount").alias("total_transaction_amount"),
            avg("amount").alias("average_transaction_amount"),
            sum(
                when(
                    transactions.status == "FAILED",
                    1,
                ).otherwise(0)
            ).alias("failed_transaction_count"),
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


def build_default_features(
    defaults: DataFrame,
) -> DataFrame:
    """Build account-level default features."""

    return (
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


def build_account_features(
    accounts: DataFrame,
) -> DataFrame:
    """Select account-level financial features."""

    return accounts.select(
        "account_id",
        "customer_id",
        "account_type",
        "balance",
        "credit_limit",
        "opened_date",
        "status",
    )


def build_customer_risk_features(
    customers: DataFrame,
    accounts: DataFrame,
    transactions: DataFrame,
    defaults: DataFrame,
) -> DataFrame:
    """Build the Gold customer-level risk feature dataset."""

    transaction_features = build_transaction_features(
        transactions
    )

    default_features = build_default_features(
        defaults
    )

    account_features = build_account_features(
        accounts
    )

    account_risk = (
        account_features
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

    account_risk = (
        account_risk
        .withColumn(
            "default_count",
            coalesce(col("default_count"), lit(0)),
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
        .withColumn(
            "transaction_count",
            coalesce(
                col("transaction_count"),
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
            "credit_utilization",
            when(
                col("credit_limit") > 0,
                col("balance") / col("credit_limit"),
            ).otherwise(0.0),
        )
    )

    return (
        customers
        .join(
            account_risk,
            on="customer_id",
            how="left",
        )
    )