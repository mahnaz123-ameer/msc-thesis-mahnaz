import pytest

from loans import calculate_loan_to_value_ratio










def test_rounding_two_decimals():
    assert calculate_loan_to_value_ratio(1, 3) == 33.33




def test_float_inputs():
    assert calculate_loan_to_value_ratio(2500.5, 10001) == pytest.approx(25.0, abs=0.01)


def test_negative_loan_amount():
    assert calculate_loan_to_value_ratio(-50000, 100000) == -50.0


def test_zero_asset_value_returns_none():
    assert calculate_loan_to_value_ratio(50000, 0) is None


def test_negative_asset_value_returns_none():
    assert calculate_loan_to_value_ratio(50000, -100) is None


def test_none_asset_value_raises_type_error():
    with pytest.raises(TypeError):
        calculate_loan_to_value_ratio(50000, None)


def test_string_loan_amount_raises_type_error():
    with pytest.raises(TypeError):
        calculate_loan_to_value_ratio("50000", 100000)
