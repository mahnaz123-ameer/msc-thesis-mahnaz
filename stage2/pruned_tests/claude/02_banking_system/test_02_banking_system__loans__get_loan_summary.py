import pytest

import loans
from loans import get_loan_summary


EXPECTED_KEYS = {
    "principal",
    "annual_rate",
    "tenure_months",
    "emi",
    "total_repayment",
    "total_interest",
}


def test_summary_has_all_keys():
    summary = get_loan_summary(100000, 12, 12)
    assert set(summary.keys()) == EXPECTED_KEYS


def test_summary_echoes_inputs():
    summary = get_loan_summary(100000, 12, 12)
    assert summary["principal"] == 100000
    assert summary["annual_rate"] == 12
    assert summary["tenure_months"] == 12


def test_emi_standard_formula():
    p, annual, n = 100000, 12, 12
    r = annual / 12 / 100
    expected = p * r * (1 + r) ** n / ((1 + r) ** n - 1)
    summary = get_loan_summary(p, annual, n)
    assert summary["emi"] == pytest.approx(expected, abs=0.01)


def test_total_repayment_is_emi_times_tenure():
    summary = get_loan_summary(100000, 12, 12)
    assert summary["total_repayment"] == pytest.approx(summary["emi"] * 12, abs=0.05)


def test_total_interest_is_repayment_minus_principal():
    summary = get_loan_summary(100000, 12, 12)
    assert summary["total_interest"] == pytest.approx(
        summary["total_repayment"] - 100000, abs=0.01
    )


def test_interest_positive_for_positive_rate():
    summary = get_loan_summary(500000, 9.5, 60)
    assert summary["total_interest"] > 0
    assert summary["total_repayment"] > 500000


def test_longer_tenure_lowers_emi_raises_interest():
    short = get_loan_summary(100000, 10, 12)
    long = get_loan_summary(100000, 10, 60)
    assert long["emi"] < short["emi"]
    assert long["total_interest"] > short["total_interest"]


def test_with_stubbed_helpers(monkeypatch):
    monkeypatch.setattr(loans, "calculate_emi", lambda p, r, n: 1000)
    monkeypatch.setattr(loans, "calculate_total_repayment", lambda emi, n: emi * n)
    monkeypatch.setattr(
        loans, "calculate_total_interest_paid", lambda p, emi, n: emi * n - p
    )
    assert get_loan_summary(10000, 5, 12) == {
        "principal": 10000,
        "annual_rate": 5,
        "tenure_months": 12,
        "emi": 1000,
        "total_repayment": 12000,
        "total_interest": 2000,
    }


def test_returns_none_when_emi_is_none(monkeypatch):
    monkeypatch.setattr(loans, "calculate_emi", lambda p, r, n: None)
    assert get_loan_summary(10000, 5, 12) is None


def test_zero_principal_returns_none():
    assert get_loan_summary(0, 10, 12) is None


def test_negative_principal_returns_none():
    assert get_loan_summary(-1000, 10, 12) is None


def test_zero_tenure_returns_none():
    assert get_loan_summary(10000, 10, 0) is None
