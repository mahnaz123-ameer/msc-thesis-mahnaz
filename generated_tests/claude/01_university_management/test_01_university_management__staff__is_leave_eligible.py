import pytest
from staff import is_leave_eligible


def test_enough_balance_returns_true():
    assert is_leave_eligible(10, 5) is True


def test_insufficient_balance_returns_false():
    assert is_leave_eligible(3, 5) is False


def test_exact_balance_returns_true():
    assert is_leave_eligible(5, 5) is True


def test_one_day_short_returns_false():
    assert is_leave_eligible(4, 5) is False


def test_fractional_days():
    assert is_leave_eligible(2.5, 2.5) is True
    assert is_leave_eligible(2.0, 2.5) is False


def test_zero_days_requested_returns_false():
    assert is_leave_eligible(10, 0) is False


def test_negative_days_requested_returns_false():
    assert is_leave_eligible(10, -3) is False


def test_zero_balance_returns_false():
    assert is_leave_eligible(0, 1) is False


def test_negative_balance_returns_false():
    assert is_leave_eligible(-2, 1) is False


def test_none_balance_returns_false():
    assert is_leave_eligible(None, 3) is False


def test_none_balance_and_zero_days_returns_false():
    assert is_leave_eligible(None, 0) is False


def test_none_days_requested_raises():
    with pytest.raises(TypeError):
        is_leave_eligible(10, None)


def test_string_days_requested_raises():
    with pytest.raises(TypeError):
        is_leave_eligible(10, "5")


def test_string_balance_raises():
    with pytest.raises(TypeError):
        is_leave_eligible("10", 5)
