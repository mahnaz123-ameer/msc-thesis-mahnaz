import pytest
from loans import is_ltv_acceptable


def test_home_loan_normal_cases():
    # Below limit
    assert is_ltv_acceptable(70, "home") is True
    # Exactly at limit
    assert is_ltv_acceptable(80, "home") is True


def test_home_loan_edge_cases():
    # Just above limit
    assert is_ltv_acceptable(80.01, "home") is False
    # Zero and negative
    assert is_ltv_acceptable(0, "home") is True
    assert is_ltv_acceptable(-10, "home") is True


def test_car_loan_normal_cases():
    # Below limit
    assert is_ltv_acceptable(80, "car") is True
    # Exactly at limit
    assert is_ltv_acceptable(85, "car") is True


def test_car_loan_edge_cases():
    # Just above limit
    assert is_ltv_acceptable(85.01, "car") is False


def test_personal_loan_normal_cases():
    # Below limit
    assert is_ltv_acceptable(90, "personal") is True
    # Exactly at limit
    assert is_ltv_acceptable(100, "personal") is True


def test_personal_loan_edge_cases():
    # Just above limit
    assert is_ltv_acceptable(100.01, "personal") is False


def test_default_loan_type():
    # Default is "home", limit is 80
    assert is_ltv_acceptable(75) is True
    assert is_ltv_acceptable(80) is True
    assert is_ltv_acceptable(81) is False


def test_unknown_loan_type():
    # Unknown loan type defaults to limit of 80 (based on implementation limits.get(loan_type, 80))
    assert is_ltv_acceptable(75, "boat") is True
    assert is_ltv_acceptable(80, "boat") is True
    assert is_ltv_acceptable(81, "boat") is False


def test_invalid_types_raises_error():
    # Comparing string or None with int/float should raise TypeError in Python 3
    with pytest.raises(TypeError):
        is_ltv_acceptable("high", "home")

    with pytest.raises(TypeError):
        is_ltv_acceptable(None, "home")
