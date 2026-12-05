import pytest
from transactions import is_suspicious_transaction


def test_normal_not_suspicious():
    # Amount is well below the threshold
    assert is_suspicious_transaction(amount=100, account_avg=50, threshold_multiplier=10) is False


def test_normal_suspicious():
    # Amount strictly exceeds the threshold (50 * 10 = 500)
    assert is_suspicious_transaction(amount=501, account_avg=50, threshold_multiplier=10) is True


def test_edge_case_exactly_at_threshold():
    # Amount is exactly equal to the threshold (50 * 10 = 500), should not be suspicious (> vs >=)
    assert is_suspicious_transaction(amount=500, account_avg=50, threshold_multiplier=10) is False


def test_custom_threshold_multiplier():
    # Using a custom multiplier of 3 (account_avg 100 * 3 = 300)
    assert is_suspicious_transaction(amount=250, account_avg=100, threshold_multiplier=3) is False
    assert is_suspicious_transaction(amount=350, account_avg=100, threshold_multiplier=3) is True


def test_account_avg_zero():
    # Account average is 0, should handle gracefully and return False
    assert is_suspicious_transaction(amount=1000, account_avg=0, threshold_multiplier=10) is False


def test_account_avg_negative():
    # Account average is negative, should return False
    assert is_suspicious_transaction(amount=100, account_avg=-50, threshold_multiplier=10) is False


def test_amount_zero_or_negative():
    # Zero or negative transaction amounts should not be suspicious
    assert is_suspicious_transaction(amount=0, account_avg=50, threshold_multiplier=10) is False
    assert is_suspicious_transaction(amount=-100, account_avg=50, threshold_multiplier=10) is False
