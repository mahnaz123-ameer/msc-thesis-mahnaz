import pytest
from billing import calculate_refund


def test_advance_greater_than_services():
    assert calculate_refund(1000, 400) == 600


def test_advance_equal_to_services():
    assert calculate_refund(300, 300) == 0


def test_advance_less_than_services_returns_zero():
    assert calculate_refund(200, 500) == 0


def test_zero_values():
    assert calculate_refund(0, 0) == 0


def test_zero_services_rendered():
    assert calculate_refund(150, 0) == 150


def test_float_rounding():
    assert calculate_refund(100.556, 0.112) == 100.44
    assert calculate_refund(50.759, 10.123) == 40.64


def test_negative_advance_returns_none():
    assert calculate_refund(-50, 10) is None


def test_negative_services_returns_none():
    assert calculate_refund(50, -10) is None


def test_both_negative_returns_none():
    assert calculate_refund(-5, -5) is None


def test_invalid_none_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_refund(None, 10)
