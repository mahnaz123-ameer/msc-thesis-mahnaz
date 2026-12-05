from fees import calculate_late_fine

import pytest


def test_zero_days_late_returns_zero():
    assert calculate_late_fine(0) == 0


def test_one_day_late_with_default_fine():
    assert calculate_late_fine(1) == 100


def test_positive_days_late_with_default_fine():
    assert calculate_late_fine(5) == 500


def test_large_number_of_days_late():
    assert calculate_late_fine(1_000_000) == 100_000_000


def test_custom_fine_per_day():
    assert calculate_late_fine(3, fine_per_day=250) == 750


def test_zero_fine_per_day():
    assert calculate_late_fine(7, fine_per_day=0) == 0


def test_float_days_late():
    assert calculate_late_fine(2.5) == pytest.approx(250.0)


def test_float_fine_per_day():
    assert calculate_late_fine(4, fine_per_day=12.5) == pytest.approx(50.0)


def test_negative_days_late_returns_none():
    assert calculate_late_fine(-1) is None


def test_large_negative_days_late_returns_none():
    assert calculate_late_fine(-1000) is None


def test_negative_days_late_returns_none_even_with_custom_fine():
    assert calculate_late_fine(-5, fine_per_day=1000) is None


def test_negative_days_late_returns_none_even_with_invalid_fine():
    assert calculate_late_fine(-1, fine_per_day=None) is None


def test_none_days_late_raises_type_error():
    with pytest.raises(TypeError):
        calculate_late_fine(None)


def test_string_days_late_raises_type_error():
    with pytest.raises(TypeError):
        calculate_late_fine("5")


def test_none_fine_per_day_raises_type_error():
    with pytest.raises(TypeError):
        calculate_late_fine(2, fine_per_day=None)
