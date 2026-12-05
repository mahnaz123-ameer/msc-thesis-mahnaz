import pytest
from fees import is_fee_cleared


def test_fee_fully_paid(monkeypatch):
    import fees
    monkeypatch.setattr(fees, "get_outstanding_fee", lambda t, p: 0.0)
    assert is_fee_cleared(1000, 1000) is True


def test_fee_overpaid(monkeypatch):
    import fees
    monkeypatch.setattr(fees, "get_outstanding_fee", lambda t, p: -50.0)
    assert is_fee_cleared(1000, 1050) is True


def test_fee_within_tolerance(monkeypatch):
    import fees
    monkeypatch.setattr(fees, "get_outstanding_fee", lambda t, p: 0.005)
    assert is_fee_cleared(1000, 999.995, tolerance=0.01) is True


def test_fee_outstanding_above_tolerance(monkeypatch):
    import fees
    monkeypatch.setattr(fees, "get_outstanding_fee", lambda t, p: 50.0)
    assert is_fee_cleared(1000, 950) is False


def test_fee_outstanding_none(monkeypatch):
    import fees
    monkeypatch.setattr(fees, "get_outstanding_fee", lambda t, p: None)
    assert is_fee_cleared(1000, "invalid") is False


def test_custom_tolerance(monkeypatch):
    import fees
    monkeypatch.setattr(fees, "get_outstanding_fee", lambda t, p: 1.5)
    # 1.5 <= tolerance of 2.0 should be True
    assert is_fee_cleared(1000, 998.5, tolerance=2.0) is True
    # 1.5 <= tolerance of 1.0 should be False
    assert is_fee_cleared(1000, 998.5, tolerance=1.0) is False
