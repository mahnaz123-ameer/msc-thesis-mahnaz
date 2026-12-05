import pytest
from lab import check_normal_range


def test_value_within_range():
    assert check_normal_range(75, (60, 100)) is True


def test_value_outside_range():
    assert check_normal_range(59, (60, 100)) is False
    assert check_normal_range(101, (60, 100)) is False


def test_boundary_values_inclusive():
    assert check_normal_range(60, (60, 100)) is True
    assert check_normal_range(100, (60, 100)) is True


def test_zero_width_range():
    assert check_normal_range(5.0, (5.0, 5.0)) is True
    assert check_normal_range(5.1, (5.0, 5.0)) is False


def test_negative_range_and_list():
    assert check_normal_range(-5, [-10, -1]) is True
    assert check_normal_range(0, [-10, -1]) is False


def test_invalid_reference_range_returns_none():
    assert check_normal_range(50, None) is None
    assert check_normal_range(50, []) is None
    assert check_normal_range(50, ()) is None
    assert check_normal_range(50, (10,)) is None
    assert check_normal_range(50, (10, 20, 30)) is None


def test_non_numeric_value_raises_type_error():
    with pytest.raises(TypeError):
        check_normal_range(None, (10, 20))
    with pytest.raises(TypeError):
        check_normal_range("75", (60, 100))
