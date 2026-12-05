import pytest
from billing import calculate_vat


def test_default_vat_15_percent():
    assert calculate_vat(1000) == 150.0


def test_custom_vat_rate():
    assert calculate_vat(1000, 5) == 50.0


def test_zero_amount():
    assert calculate_vat(0) == 0.0


def test_zero_vat_rate():
    assert calculate_vat(1000, 0) == 0.0


def test_vat_over_100_percent_allowed():
    assert calculate_vat(100, 150) == 150.0


def test_rounding_two_places():
    assert calculate_vat(33.33) == 5.0


def test_float_amount():
    assert calculate_vat(200.5, 10) == 20.05


def test_negative_amount_returns_none():
    assert calculate_vat(-100) is None


def test_negative_rate_returns_none():
    assert calculate_vat(100, -5) is None


def test_string_amount_raises_type_error():
    with pytest.raises(TypeError):
        calculate_vat("100")


def test_none_amount_raises_type_error():
    with pytest.raises(TypeError):
        calculate_vat(None)
