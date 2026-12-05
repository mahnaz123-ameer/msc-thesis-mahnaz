import pytest
from cart import calculate_vat


def test_vat_default_rate():
    assert calculate_vat(100) == 5.0


def test_vat_default_rate_other_amount():
    assert calculate_vat(250) == 12.5


def test_vat_custom_rate():
    assert calculate_vat(100, 15) == 15.0


def test_vat_custom_rate_keyword():
    assert calculate_vat(200, vat_percent=7.5) == 15.0


def test_vat_zero_subtotal():
    assert calculate_vat(0) == 0.0


def test_vat_zero_rate():
    assert calculate_vat(500, 0) == 0.0


def test_vat_rounded_to_two_decimals():
    assert calculate_vat(10.33) == round(10.33 * 0.05, 2)


def test_vat_small_amount_rounds_to_zero():
    assert calculate_vat(0.01) == 0.0


def test_vat_negative_subtotal_returns_none():
    assert calculate_vat(-1) is None


def test_vat_large_negative_subtotal_returns_none():
    assert calculate_vat(-1000, 20) is None


def test_vat_string_subtotal_raises():
    with pytest.raises(TypeError):
        calculate_vat("100")


def test_vat_none_subtotal_raises():
    with pytest.raises(TypeError):
        calculate_vat(None)


def test_vat_string_rate_raises():
    with pytest.raises(TypeError):
        calculate_vat(100, "5")
