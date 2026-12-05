import pytest
from payment import calculate_tax


def test_default_tax_rate():
    assert calculate_tax(100) == 5.0


def test_custom_tax_rate():
    assert calculate_tax(200, 10) == 20.0


def test_float_subtotal_and_tax_rate():
    assert calculate_tax(80.0, 12.5) == 10.0


def test_rounding_up():
    assert calculate_tax(33.33, 5) == 1.67


def test_rounding_down():
    assert calculate_tax(10.0, 3.333) == 0.33


def test_zero_subtotal():
    assert calculate_tax(0) == 0.0


def test_zero_tax_rate():
    assert calculate_tax(100, 0) == 0.0


def test_zero_subtotal_and_tax_rate():
    assert calculate_tax(0, 0) == 0.0


def test_small_subtotal_rounds_to_zero():
    assert calculate_tax(0.01, 5) == 0.0


def test_large_subtotal():
    assert calculate_tax(1_000_000, 8.25) == 82500.0


def test_tax_rate_over_100_percent():
    assert calculate_tax(100, 150) == 150.0


def test_negative_subtotal_returns_none():
    assert calculate_tax(-10) is None


def test_negative_float_subtotal_returns_none():
    assert calculate_tax(-0.01, 5) is None


def test_negative_tax_rate_returns_none():
    assert calculate_tax(100, -5) is None


def test_both_negative_returns_none():
    assert calculate_tax(-100, -5) is None


def test_none_subtotal_raises_type_error():
    with pytest.raises(TypeError):
        calculate_tax(None)


def test_string_subtotal_raises_type_error():
    with pytest.raises(TypeError):
        calculate_tax("100")


def test_string_tax_rate_raises_type_error():
    with pytest.raises(TypeError):
        calculate_tax(100, "5")


def test_none_tax_rate_raises_type_error():
    with pytest.raises(TypeError):
        calculate_tax(100, None)
