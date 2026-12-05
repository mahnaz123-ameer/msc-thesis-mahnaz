import pytest
from delivery import calculate_cod_charge


def test_cod_default_percent():
    assert calculate_cod_charge(1000) == 15.0


def test_cod_default_percent_small_order():
    assert calculate_cod_charge(200) == 3.0


def test_cod_custom_percent():
    assert calculate_cod_charge(500, 2) == 10.0


def test_cod_custom_percent_keyword():
    assert calculate_cod_charge(400, cod_percent=2.5) == 10.0


def test_cod_zero_percent():
    assert calculate_cod_charge(1000, 0) == 0.0


def test_cod_tiny_order_rounds_to_zero():
    assert calculate_cod_charge(0.01) == 0.0


def test_cod_rounded_to_two_decimals():
    result = calculate_cod_charge(333)
    assert result == round(333 * 0.015, 2)


def test_cod_zero_total_returns_none():
    assert calculate_cod_charge(0) is None


def test_cod_negative_total_returns_none():
    assert calculate_cod_charge(-100) is None


def test_cod_string_total_raises():
    with pytest.raises(TypeError):
        calculate_cod_charge("1000")


def test_cod_none_total_raises():
    with pytest.raises(TypeError):
        calculate_cod_charge(None)


def test_cod_string_percent_raises():
    with pytest.raises(TypeError):
        calculate_cod_charge(1000, "1.5")
