from interest import calculate_savings_interest
import pytest


def test_calculate_savings_interest_normal():
    # 1000 balance, 12% annual rate, 12 months
    # monthly rate = 12 / 100 / 12 = 0.01
    # interest = 1000 * 0.01 * 12 = 120.0
    assert calculate_savings_interest(1000, 12, 12) == 120.0


def test_calculate_savings_interest_rounding():
    # 100 balance, 5% annual rate, 1 month
    # monthly rate = 5 / 100 / 12 = 0.0041666...
    # interest = 100 * (0.05 / 12) * 1 = 0.41666... -> rounds to 0.42
    assert calculate_savings_interest(100, 5, 1) == 0.42


def test_calculate_savings_interest_zero_balance():
    assert calculate_savings_interest(0, 5, 12) is None


def test_calculate_savings_interest_negative_balance():
    assert calculate_savings_interest(-1000, 5, 12) is None


def test_calculate_savings_interest_zero_rate():
    assert calculate_savings_interest(1000, 0, 12) is None


def test_calculate_savings_interest_negative_rate():
    assert calculate_savings_interest(1000, -3.5, 12) is None


def test_calculate_savings_interest_zero_months():
    assert calculate_savings_interest(1000, 5, 0) is None


def test_calculate_savings_interest_negative_months():
    assert calculate_savings_interest(1000, 5, -6) is None
