import pytest
from fees import calculate_late_fine


def test_default_fine_per_day():
    assert calculate_late_fine(5) == 500


def test_one_day_late():
    assert calculate_late_fine(1) == 100


def test_zero_days_late():
    assert calculate_late_fine(0) == 0


def test_custom_fine_per_day():
    assert calculate_late_fine(3, fine_per_day=250) == 750


def test_zero_fine_per_day():
    assert calculate_late_fine(10, fine_per_day=0) == 0


def test_large_number_of_days():
    assert calculate_late_fine(365) == 36500


def test_float_fine_per_day():
    assert calculate_late_fine(4, fine_per_day=12.5) == pytest.approx(50.0)


def test_negative_days_returns_none():
    assert calculate_late_fine(-1) is None


@pytest.mark.parametrize("days", [-1, -5, -100])
def test_various_negative_days_return_none(days):
    assert calculate_late_fine(days) is None


def test_none_days_raises():
    with pytest.raises(TypeError):
        calculate_late_fine(None)


def test_string_days_raises():
    with pytest.raises(TypeError):
        calculate_late_fine("5")
