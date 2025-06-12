from pyspark.sql import DataFrame
from pyspark.sql.functions import col


def check_required_columns(
    df: DataFrame,
    required_columns: list[str],
) -> None:
    """Validate that all required columns exist."""

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )


def check_no_duplicates(
    df: DataFrame,
    key_columns: list[str],
) -> None:
    """Validate uniqueness of business keys."""

    duplicate_count = (
        df.groupBy(*key_columns)
        .count()
        .filter(col("count") > 1)
        .limit(1)
        .count()
    )

    if duplicate_count > 0:
        raise ValueError(
            f"Duplicate records found for keys: {key_columns}"
        )


def check_no_nulls(
    df: DataFrame,
    columns: list[str],
) -> None:
    """Validate that specified columns contain no nulls."""

    for column in columns:
        if df.filter(col(column).isNull()).limit(1).count() > 0:
            raise ValueError(
                f"Null values found in required column: {column}"
            )


def check_positive_values(
    df: DataFrame,
    column: str,
) -> None:
    """Validate that a numeric column contains positive values."""

    if df.filter(col(column) <= 0).limit(1).count() > 0:
        raise ValueError(
            f"Non-positive values found in column: {column}"
        )


def check_referential_integrity(
    child_df: DataFrame,
    child_key: str,
    parent_df: DataFrame,
    parent_key: str,
) -> None:
    """Validate that child records reference existing parent records."""

    orphan_count = (
        child_df
        .join(
            parent_df.select(col(parent_key).alias("_parent_key")),
            col(child_key) == col("_parent_key"),
            "left_anti",
        )
        .limit(1)
        .count()
    )

    if orphan_count > 0:
        raise ValueError(
            f"Referential integrity failure: "
            f"{child_key} does not exist in parent {parent_key}"
        )