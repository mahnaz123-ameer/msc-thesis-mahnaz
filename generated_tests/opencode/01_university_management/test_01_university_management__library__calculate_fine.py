from library import calculate_fine

import pytest


def test_calculate_fine_zero_days():
    assert calculate_fine(0) == 0


def test_calculate_fine_single_day():
    assert calculate_fine(1) == 10


def test_calculate_fine_multiple_days():
    assert calculate_fine(7) == 70


def test_calculate_fine_custom_fine_per_day():
    assert calculate_fine(3, fine_per_day=5) == 15


def test_calculate_fine_custom_max_fine():
    assert calculate_fine(100, fine_per_day=10, max_fine=200) == 200


def test_calculate_fine_all_custom_arguments():
    assert calculate_fine(4, fine_per_day=2, max_fine=100) == 8


def test_calculate_fine_at_max_boundary():
    assert calculate_fine(50) == 500


def test_calculate_fine_exceeds_max_boundary():
    assert calculate_fine(51) == 500


def test_calculate_fine_far_exceeds_max():
    assert calculate_fine(1000) == 500


def test_calculate_fine_negative_days_returns_none():
    assert calculate_fine(-1) is None


def test_calculate_fine_large_negative_days_returns_none():
    assert calculate_fine(-100) is None


def test_calculate_fine_zero_max_fine():
    assert calculate_fine(5, max_fine=0) == 0


def test_calculate_fine_zero_fine_per_day():
    assert calculate_fine(10, fine_per_day=0) == 0


def test_calculate_fine_float_days():
    result = calculate_fine(2.5, fine_per_day=10)
    assert result == 25.0


def test_calculate_fine_string_days_raises_type_error():
    with pytest.raises(TypeError):
        calculate_fine("five")


def test_calculate_fine_none_days_raises_type_error():
    with pytest.raises(TypeError):
        calculate_fine(None)
