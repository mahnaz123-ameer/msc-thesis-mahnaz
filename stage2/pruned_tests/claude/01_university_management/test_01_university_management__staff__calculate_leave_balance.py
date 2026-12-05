import pytest
from staff import calculate_leave_balance


def test_normal_balance():
    assert calculate_leave_balance(20, 5) == 15


def test_no_leave_used():
    assert calculate_leave_balance(20, 0) == 20


def test_all_leave_used():
    assert calculate_leave_balance(20, 20) == 0


def test_overused_leave_clamped_to_zero():
    assert calculate_leave_balance(10, 15) == 0


def test_zero_total_zero_used():
    assert calculate_leave_balance(0, 0) == 0


def test_zero_total_some_used():
    assert calculate_leave_balance(0, 3) == 0


def test_fractional_days():
    assert calculate_leave_balance(10.5, 2.5) == pytest.approx(8.0)


def test_negative_total_returns_none():
    assert calculate_leave_balance(-1, 0) is None


def test_negative_used_returns_none():
    assert calculate_leave_balance(10, -1) is None


def test_both_negative_returns_none():
    assert calculate_leave_balance(-5, -5) is None


def test_large_values():
    assert calculate_leave_balance(10**6, 1) == 10**6 - 1


def test_none_total_raises():
    with pytest.raises(TypeError):
        calculate_leave_balance(None, 1)


def test_string_used_raises():
    with pytest.raises(TypeError):
        calculate_leave_balance(10, "2")
