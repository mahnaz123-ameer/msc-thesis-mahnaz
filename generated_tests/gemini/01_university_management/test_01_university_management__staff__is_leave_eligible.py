import pytest
from staff import is_leave_eligible


def test_normal_eligible():
    # Staff has more than enough leave balance
    assert is_leave_eligible(10, 5) is True


def test_normal_exact_balance():
    # Staff requests exact amount of remaining leave
    assert is_leave_eligible(5, 5) is True


def test_normal_not_eligible():
    # Staff requests more leave than available balance
    assert is_leave_eligible(3, 5) is False


def test_edge_case_zero_balance_positive_request():
    # Zero leave balance with a positive request
    assert is_leave_eligible(0, 5) is False


def test_edge_case_zero_request():
    # Requesting 0 days (invalid request per days_requested <= 0)
    assert is_leave_eligible(10, 0) is False


def test_edge_case_negative_request():
    # Requesting negative days
    assert is_leave_eligible(10, -2) is False


def test_edge_case_negative_balance():
    # Negative leave balance with valid request
    assert is_leave_eligible(-5, 2) is False


def test_invalid_input_none_balance():
    # Leave balance is None
    assert is_leave_eligible(None, 5) is False
