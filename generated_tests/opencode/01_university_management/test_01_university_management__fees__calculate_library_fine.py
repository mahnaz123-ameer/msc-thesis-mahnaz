import pytest

from fees import calculate_library_fine


def test_normal_fine():
    assert calculate_library_fine(5) == 50


def test_single_day_overdue():
    assert calculate_library_fine(1) == 10


def test_zero_days_overdue():
    assert calculate_library_fine(0) == 0


def test_negative_days_overdue_returns_none():
    assert calculate_library_fine(-1) is None


def test_large_negative_days_overdue_returns_none():
    assert calculate_library_fine(-100) is None


def test_fine_below_cap():
    assert calculate_library_fine(10) == 100


def test_fine_exactly_at_cap():
    assert calculate_library_fine(50) == 500


def test_fine_above_cap_is_capped():
    assert calculate_library_fine(51) == 500


def test_fine_far_above_cap_is_capped():
    assert calculate_library_fine(1000) == 500


def test_custom_fine_per_day():
    assert calculate_library_fine(5, fine_per_day=20) == 100


def test_custom_max_fine():
    assert calculate_library_fine(10, fine_per_day=20, max_fine=150) == 150


def test_custom_fine_per_day_and_max_fine_not_reached():
    assert calculate_library_fine(5, fine_per_day=20, max_fine=200) == 100


def test_zero_fine_per_day():
    assert calculate_library_fine(10, fine_per_day=0) == 0


def test_zero_max_fine():
    assert calculate_library_fine(10, max_fine=0) == 0


def test_float_days_overdue():
    assert calculate_library_fine(2.5) == 25


def test_float_fine_per_day():
    assert calculate_library_fine(3, fine_per_day=2.5) == 7.5


def test_none_days_overdue_raises_type_error():
    with pytest.raises(TypeError):
        calculate_library_fine(None)


def test_string_days_overdue_raises_type_error():
    with pytest.raises(TypeError):
        calculate_library_fine("5")


def test_none_fine_per_day_raises_type_error():
    with pytest.raises(TypeError):
        calculate_library_fine(5, fine_per_day=None)


def test_string_fine_per_day_raises_type_error():
    with pytest.raises(TypeError):
        calculate_library_fine(5, fine_per_day="10")


def test_none_max_fine_raises_type_error():
    with pytest.raises(TypeError):
        calculate_library_fine(5, max_fine=None)


def test_string_max_fine_raises_type_error():
    with pytest.raises(TypeError):
        calculate_library_fine(5, max_fine="500")
