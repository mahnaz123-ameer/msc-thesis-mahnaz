import pytest
from library import calculate_fine


def test_normal_fine():
    assert calculate_fine(7) == 70


def test_one_day_overdue():
    assert calculate_fine(1) == 10


def test_zero_days_no_fine():
    assert calculate_fine(0) == 0


def test_just_below_cap():
    assert calculate_fine(49) == 490


def test_exactly_at_cap():
    assert calculate_fine(50) == 500


def test_above_cap_is_capped():
    assert calculate_fine(51) == 500
    assert calculate_fine(10000) == 500


def test_custom_fine_per_day():
    assert calculate_fine(5, fine_per_day=20) == 100


def test_custom_max_fine():
    assert calculate_fine(30, max_fine=100) == 100


def test_custom_rate_and_cap_below_cap():
    assert calculate_fine(2, fine_per_day=40, max_fine=100) == 80


def test_zero_fine_per_day():
    assert calculate_fine(10, fine_per_day=0) == 0


def test_negative_days_returns_none():
    assert calculate_fine(-1) is None


def test_none_days_raises():
    with pytest.raises(TypeError):
        calculate_fine(None)


def test_string_days_raises():
    with pytest.raises(TypeError):
        calculate_fine("5")
