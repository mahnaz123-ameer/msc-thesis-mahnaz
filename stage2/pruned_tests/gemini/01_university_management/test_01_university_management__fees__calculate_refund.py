from fees import calculate_refund
import pytest


def test_normal_case_midway():
    # 5 weeks completed out of 10 total (50% elapsed, 50% refund)
    # paid_amount = 1000. Expected refund = 500.0
    assert calculate_refund(1000, 5, 10) == 500.0


def test_early_dropout_capped_at_75_percent():
    # 0 weeks completed out of 10 total (100% refund, but capped at 75%)
    # paid_amount = 1000. Expected refund = 750.0
    assert calculate_refund(1000, 0, 10) == 750.0


def test_dropout_just_under_75_percent_refund():
    # 1 week completed out of 10 total (90% refund, capped at 75%)
    # paid_amount = 1000. Expected refund = 750.0
    assert calculate_refund(1000, 1, 10) == 750.0


def test_dropout_at_exact_75_percent_refund_threshold():
    # (1 - completed / 10) * 100 = 75 => completed / 10 = 0.25 => completed = 2.5 (using integer weeks: e.g., 2 weeks = 80% unreturned -> capped at 75%)
    # Let's test 3 weeks out of 10 -> (1 - 3/10) * 100 = 70% refund.
    # paid_amount = 1000. Expected refund = 700.0
    assert calculate_refund(1000, 3, 10) == 700.0


def test_completed_weeks_equals_total_weeks():
    # Completed all weeks, should get 0 refund
    assert calculate_refund(1000, 10, 10) == 0


def test_completed_weeks_greater_than_total_weeks():
    # Completed more than total weeks, should get 0 refund
    assert calculate_refund(1000, 12, 10) == 0


def test_zero_paid_amount():
    assert calculate_refund(0, 2, 10) == 0.0


def test_rounding_precision():
    # paid_amount = 333.33, 5 weeks out of 10 (50% refund)
    # 333.33 * 0.5 = 166.665 -> rounded to 2 decimal places (usually 166.67)
    assert calculate_refund(333.33, 5, 10) == 166.67


def test_invalid_negative_paid_amount():
    assert calculate_refund(-100, 2, 10) is None


def test_invalid_negative_completed_weeks():
    assert calculate_refund(1000, -1, 10) is None


def test_invalid_zero_total_weeks():
    assert calculate_refund(1000, 2, 0) is None


def test_invalid_negative_total_weeks():
    assert calculate_refund(1000, 2, -5) is None
