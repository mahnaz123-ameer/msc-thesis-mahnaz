import pytest
from fraud import calculate_fraud_probability


def test_normal_risk_score():
    # Test standard values within the 0-100 range
    assert calculate_fraud_probability(0) == 0.0
    assert calculate_fraud_probability(50) == 42.5
    assert calculate_fraud_probability(100) == 85.0


def test_rounding_precision():
    # Test values that require rounding to 2 decimal places
    # e.g., 33 * 0.85 = 28.05
    assert calculate_fraud_probability(33) == 28.05
    # e.g., 33.3 * 0.85 = 28.305 -> rounds to 28.31
    assert calculate_fraud_probability(33.3) == 28.31


def test_edge_cases_boundaries():
    # Test exact boundary conditions
    assert calculate_fraud_probability(0.0) == 0.0
    assert calculate_fraud_probability(100.0) == 85.0


def test_invalid_inputs_below_range():
    # Test risk scores less than 0
    assert calculate_fraud_probability(-0.01) is None
    assert calculate_fraud_probability(-50) is None


def test_invalid_inputs_above_range():
    # Test risk scores greater than 100
    assert calculate_fraud_probability(100.01) is None
    assert calculate_fraud_probability(150) is None
