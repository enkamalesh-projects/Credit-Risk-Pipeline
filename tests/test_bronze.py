from src.bronze.bronze_ingestion import DATASETS


def test_expected_datasets_exist():
    assert set(DATASETS) == {
        "customers",
        "accounts",
        "transactions",
        "defaults",
    }


def test_dataset_filenames_are_csv():
    for filename in DATASETS.values():
        assert filename.endswith(".csv")