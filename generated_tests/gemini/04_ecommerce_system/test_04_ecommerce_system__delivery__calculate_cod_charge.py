import pytest
from delivery import calculate_cod_charge


def test_calculate_cod_charge_normal():
    # Test standard order total with default percentage (1.5%)
    # 100 * 0.015 = 1.5
    assert calculate_cod_charge(100) == 1.5


def test_calculate_cod_charge_custom_percent():
    # Test standard order total with custom percentage (2.0%)
    # 200 * 0.02 = 4.0
    assert calculate_cod_charge(200, cod_percent=2.0) == 4.0


def test_calculate_cod_charge_rounding():
    # Test order total that requires rounding to 2 decimal places
    # 155.55 * 0.015 = 2.33325 -> rounds to 2.33
    assert calculate_cod_charge(155.55, cod_percent=1.5) == 2.33


def test_calculate_cod_charge_zero_order_total():
    # Edge case: order total is zero should return None
    assert calculate_cod_charge(0) is None


def test_calculate_cod_charge_negative_order_total():
    # Edge case: negative order total should return None
    assert calculate_cod_charge(-50.0) is None


def test_calculate_cod_charge_zero_percent():
    # Edge case: zero COD percentage
    assert calculate_cod_charge(100.0, cod_percent=0.0) == 0.0
