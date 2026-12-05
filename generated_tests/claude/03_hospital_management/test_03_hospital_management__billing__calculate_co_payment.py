import pytest
from billing import calculate_co_payment


def test_twenty_percent_co_pay():
    assert calculate_co_payment(1000, 20) == 200.0


def test_zero_co_pay():
    assert calculate_co_payment(1000, 0) == 0.0


def test_full_co_pay():
    assert calculate_co_payment(1000, 100) == 1000.0


def test_zero_bill():
    assert calculate_co_payment(0, 50) == 0.0


def test_rounding_to_two_places():
    assert calculate_co_payment(100, 33.333) == 33.33


def test_float_bill():
    assert calculate_co_payment(250.5, 10) == 25.05


def test_negative_bill_returns_none():
    assert calculate_co_payment(-100, 10) is None


def test_negative_percent_returns_none():
    assert calculate_co_payment(100, -10) is None


def test_percent_above_100_returns_none():
    assert calculate_co_payment(100, 150) is None


def test_boundary_percent_values_valid():
    assert calculate_co_payment(500, 0) is not None
    assert calculate_co_payment(500, 100) is not None


def test_string_bill_raises_type_error():
    with pytest.raises(TypeError):
        calculate_co_payment("100", 10)


def test_none_percent_raises_type_error():
    with pytest.raises(TypeError):
        calculate_co_payment(100, None)
