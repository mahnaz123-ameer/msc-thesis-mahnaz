import pytest

import interest
from interest import calculate_fd_interest_earned


def test_positive_rate_earns_positive_interest():
    result = calculate_fd_interest_earned(100000, 10, 1)
    assert result is not None
    assert result > 0


def test_quarterly_compounding_value():
    # P * (1 + r/4)^(4t) - P  for P=100000, r=10%, t=1
    expected = round(100000 * (1 + 0.10 / 4) ** 4 - 100000, 2)
    assert calculate_fd_interest_earned(100000, 10, 1) == pytest.approx(expected, abs=0.01)


def test_compound_interest_exceeds_simple_interest():
    # Compounded interest over multiple years should exceed simple interest
    result = calculate_fd_interest_earned(100000, 10, 3)
    assert result > 100000 * 0.10 * 3


def test_longer_tenure_earns_more():
    assert calculate_fd_interest_earned(50000, 8, 5) > calculate_fd_interest_earned(50000, 8, 1)


def test_higher_rate_earns_more():
    assert calculate_fd_interest_earned(50000, 12, 2) > calculate_fd_interest_earned(50000, 6, 2)


def test_result_rounded_to_two_decimals():
    result = calculate_fd_interest_earned(12345.67, 7.3, 2)
    assert result == round(result, 2)


def test_uses_maturity_minus_principal(monkeypatch):
    monkeypatch.setattr(
        interest, "calculate_fixed_deposit_maturity", lambda p, r, y, c: 1234.5678
    )
    assert calculate_fd_interest_earned(1000, 5, 1) == 234.57


def test_passes_arguments_to_maturity_function(monkeypatch):
    calls = []

    def fake(principal, rate, years, compounding):
        calls.append((principal, rate, years, compounding))
        return principal

    monkeypatch.setattr(interest, "calculate_fixed_deposit_maturity", fake)
    calculate_fd_interest_earned(1000, 5, 2, compounding="monthly")
    assert calls == [(1000, 5, 2, "monthly")]


def test_default_compounding_is_quarterly(monkeypatch):
    seen = {}

    def fake(principal, rate, years, compounding):
        seen["compounding"] = compounding
        return principal + 10

    monkeypatch.setattr(interest, "calculate_fixed_deposit_maturity", fake)
    assert calculate_fd_interest_earned(1000, 5, 1) == 10
    assert seen["compounding"] == "quarterly"


def test_maturity_equal_to_principal_gives_zero(monkeypatch):
    monkeypatch.setattr(interest, "calculate_fixed_deposit_maturity", lambda p, r, y, c: p)
    assert calculate_fd_interest_earned(5000, 0, 1) == 0


def test_returns_none_when_maturity_is_none(monkeypatch):
    monkeypatch.setattr(interest, "calculate_fixed_deposit_maturity", lambda p, r, y, c: None)
    assert calculate_fd_interest_earned(1000, 5, 1) is None


def test_zero_principal_returns_none_or_zero():
    result = calculate_fd_interest_earned(0, 10, 1)
    assert result is None or result == 0


def test_negative_principal_returns_none():
    assert calculate_fd_interest_earned(-1000, 10, 1) is None
