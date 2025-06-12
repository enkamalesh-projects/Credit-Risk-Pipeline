EXPECTED_FEATURES = {
    "transaction_count",
    "active_transaction_days",
    "total_transaction_amount",
    "average_transaction_amount",
    "failed_transaction_count",
    "failed_transaction_rate",
    "default_count",
    "total_default_amount",
    "total_recovery_amount",
    "credit_utilization",
}


def test_expected_risk_features_are_defined():
    assert "transaction_count" in EXPECTED_FEATURES
    assert "credit_utilization" in EXPECTED_FEATURES
    assert "default_count" in EXPECTED_FEATURES


def test_risk_feature_count():
    assert len(EXPECTED_FEATURES) == 10