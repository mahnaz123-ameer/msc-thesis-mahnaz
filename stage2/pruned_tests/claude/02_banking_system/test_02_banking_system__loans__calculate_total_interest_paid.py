import pytest

import loans
from loans import calculate_total_interest_paid


def test_typical_interest_paid():
    # EMI 1000 for 12 months = 12000 total, principal 10000 -> interest 2000
    assert calculate_total_interest_paid(10000, 1000, 12) == pytest.approx(2000)


def test_zero_interest_when_total_equals_principal():
    assert calculate_total_interest_paid(12000, 1000, 12) == pytest.approx(0)


def test_negative_when_total_less_than_principal():
    assert calculate_total_interest_paid(15000, 1000, 12) == pytest.approx(-3000)


def test_float_values_rounded():
    result = calculate_total_interest_paid(10000, 888.49, 12)
    assert result == pytest.approx(661.88, abs=0.01)
    assert result == round(result, 2)


def test_single_month():
    assert calculate_total_interest_paid(1000, 1010, 1) == pytest.approx(10)


def test_uses_total_repayment_helper(monkeypatch):
    monkeypatch.setattr(loans, "calculate_total_repayment", lambda emi, n: 5555.555)
    assert calculate_total_interest_paid(5000, 0, 0) == 555.56


def test_passes_args_to_helper(monkeypatch):
    calls = []

    def fake(emi, tenure):
        calls.append((emi, tenure))
        return 100

    monkeypatch.setattr(loans, "calculate_total_repayment", fake)
    calculate_total_interest_paid(50, 10, 10)
    assert calls == [(10, 10)]


def test_returns_none_when_helper_returns_none(monkeypatch):
    monkeypatch.setattr(loans, "calculate_total_repayment", lambda emi, n: None)
    assert calculate_total_interest_paid(10000, 1000, 12) is None


def test_zero_tenure_returns_none():
    assert calculate_total_interest_paid(10000, 1000, 0) is None


def test_negative_emi_returns_none():
    assert calculate_total_interest_paid(10000, -1000, 12) is None


def test_none_principal_raises_type_error():
    with pytest.raises(TypeError):
        calculate_total_interest_paid(None, 1000, 12)
