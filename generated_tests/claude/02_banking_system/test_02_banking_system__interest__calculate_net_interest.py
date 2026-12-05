import pytest

import interest
from interest import calculate_net_interest


def test_default_tax_rate_ten_percent():
    assert calculate_net_interest(1000) == pytest.approx(900)


def test_custom_tax_rate():
    assert calculate_net_interest(1000, tax_rate_percent=15) == pytest.approx(850)


def test_zero_tax_rate_returns_full_interest():
    assert calculate_net_interest(1000, tax_rate_percent=0) == pytest.approx(1000)


def test_full_tax_rate_returns_zero():
    assert calculate_net_interest(1000, tax_rate_percent=100) == pytest.approx(0)


def test_result_rounded_to_two_decimals():
    result = calculate_net_interest(1234.567)
    assert result == round(result, 2)


def test_net_never_exceeds_gross_for_positive_tax():
    assert calculate_net_interest(5000, 20) < 5000


def test_uses_tax_from_helper(monkeypatch):
    monkeypatch.setattr(interest, "calculate_tax_on_interest", lambda i, r: 123.456)
    assert calculate_net_interest(1000, 10) == 876.54


def test_passes_arguments_to_helper(monkeypatch):
    calls = []

    def fake(interest_earned, tax_rate_percent):
        calls.append((interest_earned, tax_rate_percent))
        return 0

    monkeypatch.setattr(interest, "calculate_tax_on_interest", fake)
    assert calculate_net_interest(500, 25) == 500
    assert calls == [(500, 25)]


def test_default_tax_rate_passed_to_helper(monkeypatch):
    seen = {}

    def fake(interest_earned, tax_rate_percent):
        seen["rate"] = tax_rate_percent
        return 0

    monkeypatch.setattr(interest, "calculate_tax_on_interest", fake)
    calculate_net_interest(100)
    assert seen["rate"] == 10


def test_returns_none_when_tax_is_none(monkeypatch):
    monkeypatch.setattr(interest, "calculate_tax_on_interest", lambda i, r: None)
    assert calculate_net_interest(1000) is None


def test_zero_interest():
    result = calculate_net_interest(0)
    assert result is None or result == 0


def test_negative_interest_returns_none():
    assert calculate_net_interest(-100) is None
