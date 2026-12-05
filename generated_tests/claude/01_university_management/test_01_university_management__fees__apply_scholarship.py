import pytest
from fees import apply_scholarship


def test_half_scholarship():
    assert apply_scholarship(10000, 50) == 5000


def test_zero_scholarship():
    assert apply_scholarship(10000, 0) == 10000


def test_full_scholarship():
    assert apply_scholarship(10000, 100) == 0


def test_partial_scholarship():
    assert apply_scholarship(1000, 25) == 750


def test_rounding_two_decimals():
    assert apply_scholarship(100, 33.333) == pytest.approx(66.67)


def test_float_fee():
    assert apply_scholarship(99.99, 10) == pytest.approx(89.99)


def test_zero_fee():
    assert apply_scholarship(0, 50) == 0


def test_negative_percent_returns_none():
    assert apply_scholarship(1000, -1) is None


def test_percent_over_100_returns_none():
    assert apply_scholarship(1000, 100.01) is None


def test_negative_fee_returns_none():
    assert apply_scholarship(-100, 10) is None


def test_invalid_percent_checked_before_fee():
    assert apply_scholarship(-100, 150) is None


def test_returns_float():
    assert isinstance(apply_scholarship(1000, 10), float)


def test_string_fee_raises_type_error():
    with pytest.raises(TypeError):
        apply_scholarship("1000", 10)


def test_none_percent_raises_type_error():
    with pytest.raises(TypeError):
        apply_scholarship(1000, None)
