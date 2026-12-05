import pytest
from fraud import detect_round_number_pattern


def test_empty_transactions():
    """Test that an empty list of transactions returns False."""
    assert detect_round_number_pattern([]) is False


def test_below_threshold():
    """Test when the count of round numbers is strictly less than the threshold."""
    transactions = [
        {"amount": 1000},
        {"amount": 2000},
        {"amount": 500},
        {"amount": 1500},
    ]
    # Default threshold is 5, but there are only 2 round numbers (1000, 2000)
    assert detect_round_number_pattern(transactions) is False


def test_exact_threshold():
    """Test when the count of round numbers equals the threshold."""
    transactions = [
        {"amount": 1000},
        {"amount": 2000},
        {"amount": 3000},
        {"amount": 4000},
        {"amount": 5000},
        {"amount": 123},
    ]
    # Exactly 5 round numbers, default threshold is 5
    assert detect_round_number_pattern(transactions) is True


def test_above_threshold():
    """Test when the count of round numbers exceeds the threshold."""
    transactions = [
        {"amount": 1000},
        {"amount": 10000},
        {"amount": 0},
        {"amount": 5000},
        {"amount": 2000},
        {"amount": 3000},
    ]
    # 6 round numbers, default threshold is 5
    assert detect_round_number_pattern(transactions) is True


def test_custom_threshold():
    """Test with a custom threshold value."""
    transactions = [
        {"amount": 1000},
        {"amount": 2000},
        {"amount": 500},
    ]
    # 2 round numbers, custom threshold set to 2
    assert detect_round_number_pattern(transactions, threshold=2) is True

    # 2 round numbers, custom threshold set to 3
    assert detect_round_number_pattern(transactions, threshold=3) is False


def test_zero_and_negative_round_amounts():
    """Test that zero and negative multiples of 1000 are correctly identified as round numbers."""
    transactions = [
        {"amount": 0},
        {"amount": -1000},
        {"amount": -5000},
        {"amount": 1000},
        {"amount": 2000},
    ]
    # Exactly 5 round numbers (0, -1000, -5000, 1000, 2000)
    assert detect_round_number_pattern(transactions, threshold=5) is True


def test_non_round_numbers():
    """Test transactions that are not multiples of 1000."""
    transactions = [
        {"amount": 999},
        {"amount": 1001},
        {"amount": 5050},
        {"amount": 9999},
        {"amount": 10001},
    ]
    assert detect_round_number_pattern(transactions, threshold=1) is False
