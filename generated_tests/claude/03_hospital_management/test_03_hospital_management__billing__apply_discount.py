import pytest
from billing import apply_discount


def test_ten_percent_discount():
    assert apply_discount(1000, 10) == 900.0


def test_zero_discount_returns_bill():
    assert apply_discount(1000, 0) == 1000.0


def test_full_discount_returns_zero():
    assert apply_discount(1000, 100) == 0.0


def test_fractional_discount_rounded_to_two_places():
    assert apply_discount(100, 33.33) == 66.67


def test_float_bill():
    assert apply_discount(250.50, 50) == 125.25


def test_reason_does_not_affect_result():
    assert apply_discount(500, 20, reason="senior citizen") == apply_discount(500, 20)


def test_zero_bill():
    assert apply_discount(0, 50) == 0.0


def test_negative_bill_returns_none():
    assert apply_discount(-100, 10) is None


def test_negative_discount_returns_none():
    assert apply_discount(100, -1) is None


def test_discount_over_100_returns_none():
    assert apply_discount(100, 100.01) is None


def test_result_is_rounded():
    result = apply_discount(99.99, 15)
    assert result == round(result, 2)
    assert result == pytest.approx(84.99, abs=0.01)


def test_string_bill_raises_type_error():
    with pytest.raises(TypeError):
        apply_discount("100", 10)


def test_none_discount_raises_type_error():
    with pytest.raises(TypeError):
        apply_discount(100, None)
