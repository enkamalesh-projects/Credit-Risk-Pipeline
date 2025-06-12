from src.bronze.bronze_ingestion import DATASETS


def test_silver_source_datasets_are_defined():
    assert len(DATASETS) == 4


def test_required_source_tables_exist():
    required = {
        "customers",
        "accounts",
        "transactions",
        "defaults",
    }

    assert required.issubset(DATASETS.keys())