from pyspark.sql import DataFrame
from pyspark.sql.functions import col, to_date


def standardize_customers(df: DataFrame) -> DataFrame:
    """Clean and standardize customer data."""

    return (
        df
        .withColumn("date_of_birth", to_date("date_of_birth"))
        .withColumn("open_date", to_date("open_date"))
        .withColumn("annual_income", col("annual_income").cast("double"))
        .dropDuplicates(["customer_id"])
    )


def standardize_accounts(df: DataFrame) -> DataFrame:
    """Clean and standardize account data."""

    return (
        df
        .withColumn("opened_date", to_date("opened_date"))
        .withColumn("balance", col("balance").cast("double"))
        .withColumn("credit_limit", col("credit_limit").cast("double"))
        .dropDuplicates(["account_id"])
    )


def standardize_transactions(df: DataFrame) -> DataFrame:
    """Clean and standardize transaction data."""

    return (
        df
        .withColumn(
            "transaction_date",
            to_date("transaction_date"),
        )
        .withColumn(
            "amount",
            col("amount").cast("double"),
        )
        .dropDuplicates(["transaction_id"])
    )


def standardize_defaults(df: DataFrame) -> DataFrame:
    """Clean and standardize default data."""

    return (
        df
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
        .dropDuplicates(["account_id", "default_date"])
    )


def validate_positive_amounts(df: DataFrame) -> DataFrame:
    """Keep records with valid positive financial amounts."""

    return df.filter(col("amount") > 0)


def validate_accounts(df: DataFrame) -> DataFrame:
    """Validate account financial values."""

    return df.filter(
        (col("balance") >= 0)
        & (col("credit_limit") > 0)
    )