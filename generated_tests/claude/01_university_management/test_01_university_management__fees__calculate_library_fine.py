import pytest
from fees import calculate_library_fine


def test_normal_fine():
    assert calculate_library_fine(5) == 50


def test_zero_days():
    assert calculate_library_fine(0) == 0


def test_fine_just_below_cap():
    assert calculate_library_fine(49) == 490


def test_fine_exactly_at_cap():
    assert calculate_library_fine(50) == 500


def test_fine_above_cap_is_capped():
    assert calculate_library_fine(51) == 500
    assert calculate_library_fine(1000) == 500


def test_custom_fine_per_day():
    assert calculate_library_fine(4, fine_per_day=25) == 100


def test_custom_max_fine():
    assert calculate_library_fine(30, max_fine=200) == 200


def test_custom_rate_and_cap():
    assert calculate_library_fine(3, fine_per_day=50, max_fine=120) == 120


def test_zero_max_fine():
    assert calculate_library_fine(10, max_fine=0) == 0


def test_negative_days_returns_none():
    assert calculate_library_fine(-1) is None


def test_none_days_raises():
    with pytest.raises(TypeError):
        calculate_library_fine(None)


def test_string_days_raises():
    with pytest.raises(TypeError):
        calculate_library_fine("3")
