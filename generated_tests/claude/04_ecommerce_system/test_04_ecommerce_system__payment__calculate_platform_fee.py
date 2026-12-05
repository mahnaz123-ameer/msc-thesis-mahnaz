import pytest
from payment import calculate_platform_fee


def test_fee_default_percent():
    assert calculate_platform_fee(1000) == 15.0


def test_fee_default_percent_small():
    assert calculate_platform_fee(200) == 3.0


def test_fee_custom_percent():
    assert calculate_platform_fee(200, 2.5) == 5.0


def test_fee_custom_percent_keyword():
    assert calculate_platform_fee(1000, fee_percent=0) == 0.0


def test_fee_zero_subtotal():
    assert calculate_platform_fee(0) == 0.0


def test_fee_tiny_subtotal_rounds_to_zero():
    assert calculate_platform_fee(0.1) == 0.0


def test_fee_rounded_two_decimals():
    assert calculate_platform_fee(123.45) == round(123.45 * 0.015, 2)


def test_fee_negative_subtotal_returns_none():
    assert calculate_platform_fee(-0.01) is None


def test_fee_large_negative_subtotal_returns_none():
    assert calculate_platform_fee(-1000, 3) is None


def test_fee_none_subtotal_raises():
    with pytest.raises(TypeError):
        calculate_platform_fee(None)


def test_fee_string_subtotal_raises():
    with pytest.raises(TypeError):
        calculate_platform_fee("100")


def test_fee_string_percent_raises():
    with pytest.raises(TypeError):
        calculate_platform_fee(100, "1.5")
