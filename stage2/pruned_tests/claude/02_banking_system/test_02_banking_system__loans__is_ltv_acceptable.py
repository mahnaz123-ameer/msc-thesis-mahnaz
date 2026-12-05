import pytest

from loans import is_ltv_acceptable


def test_home_default_within_limit():
    assert is_ltv_acceptable(75) is True


def test_home_default_at_limit():
    assert is_ltv_acceptable(80) is True


def test_home_default_above_limit():
    assert is_ltv_acceptable(80.01) is False


def test_explicit_home_type():
    assert is_ltv_acceptable(80, loan_type="home") is True
    assert is_ltv_acceptable(81, loan_type="home") is False


def test_car_at_limit():
    assert is_ltv_acceptable(85, loan_type="car") is True


def test_car_above_limit():
    assert is_ltv_acceptable(85.5, loan_type="car") is False


def test_car_allows_more_than_home():
    assert is_ltv_acceptable(83, loan_type="car") is True
    assert is_ltv_acceptable(83, loan_type="home") is False


def test_personal_at_limit():
    assert is_ltv_acceptable(100, loan_type="personal") is True


def test_personal_above_limit():
    assert is_ltv_acceptable(101, loan_type="personal") is False


def test_unknown_type_defaults_to_80():
    assert is_ltv_acceptable(80, loan_type="boat") is True
    assert is_ltv_acceptable(81, loan_type="boat") is False


def test_loan_type_case_sensitive_falls_back_to_default():
    assert is_ltv_acceptable(85, loan_type="CAR") is False


def test_none_loan_type_defaults_to_80():
    assert is_ltv_acceptable(80, loan_type=None) is True


def test_zero_ltv_acceptable():
    assert is_ltv_acceptable(0) is True


def test_negative_ltv_acceptable():
    assert is_ltv_acceptable(-10) is True


def test_none_ltv_raises_type_error():
    with pytest.raises(TypeError):
        is_ltv_acceptable(None)


def test_string_ltv_raises_type_error():
    with pytest.raises(TypeError):
        is_ltv_acceptable("75")


def test_unhashable_loan_type_raises_type_error():
    with pytest.raises(TypeError):
        is_ltv_acceptable(50, loan_type=["home"])
