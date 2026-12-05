import pytest
from interest import calculate_penalty_for_early_fd_withdrawal


def test_normal_case_with_default_penalty():
    # Principal: 100,000, Rate: 6.0%, Months held: 6, Default penalty rate: 1.0%
    # Effective rate = 6.0 - 1.0 = 5.0%
    # Interest = 100000 * (0.05 / 12) * 6 = 100000 * 0.00416666... * 6 = 2500.0
    result = calculate_penalty_for_early_fd_withdrawal(100000, 6.0, 6)
    assert result == 2500.0


def test_normal_case_with_custom_penalty():
    # Principal: 50,000, Rate: 7.0%, Months held: 12, Custom penalty rate: 2.0%
    # Effective rate = 7.0 - 2.0 = 5.0%
    # Interest = 50000 * (0.05 / 12) * 12 = 50000 * 0.05 = 2500.0
    result = calculate_penalty_for_early_fd_withdrawal(50000, 7.0, 12, penalty_rate=2.0)
    assert result == 2500.0


def test_effective_rate_floors_at_zero():
    # Principal: 10,000, Rate: 3.0%, Months held: 6, Penalty rate: 4.0%
    # Effective rate = max(0, 3.0 - 4.0) = 0
    # Interest = 0
    result = calculate_penalty_for_early_fd_withdrawal(10000, 3.0, 6, penalty_rate=4.0)
    assert result == 0.0


def test_edge_case_zero_months_held():
    # Months held = 0 should yield 0.0 interest
    result = calculate_penalty_for_early_fd_withdrawal(100000, 6.0, 0)
    assert result == 0.0


def test_edge_case_zero_principal():
    # Principal = 0 should be invalid and return None
    result = calculate_penalty_for_early_fd_withdrawal(0, 6.0, 6)
    assert result is None


def test_invalid_input_negative_principal():
    # Negative principal should return None
    result = calculate_penalty_for_early_fd_withdrawal(-5000, 6.0, 6)
    assert result is None


def test_invalid_input_negative_months_held():
    # Negative months held should return None
    result = calculate_penalty_for_early_fd_withdrawal(10000, 6.0, -1)
    assert result is None


def test_rounding_precision():
    # Testing that the result is rounded to 2 decimal places
    # Principal: 10,000, Rate: 5.0%, Months held: 3, Default penalty: 1.0%
    # Effective rate = 4.0%
    # Interest = 10000 * (0.04 / 12) * 3 = 100.0
    result = calculate_penalty_for_early_fd_withdrawal(10000, 5.0, 3)
    assert result == 100.0

    # Another rounding case
    # Principal: 10,345, Rate: 5.5%, Months held: 7, Penalty: 1.0%
    # Effective rate = 4.5%
    # Interest = 10345 * (0.045 / 12) * 7 = 271.55625 -> rounds to 271.56
    result = calculate_penalty_for_early_fd_withdrawal(10345, 5.5, 7)
    assert result == 271.56
