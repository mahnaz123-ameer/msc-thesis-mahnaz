import pytest
from payment import get_failed_payments


def test_returns_only_failed():
    payments = {
        "p1": {"status": "failed"},
        "p2": {"status": "completed"},
        "p3": {"status": "failed"},
        "p4": {"status": "pending"},
    }
    result = get_failed_payments(payments)
    assert set(result) == {"p1", "p3"}
    assert result["p1"] is payments["p1"]


def test_no_failed():
    assert get_failed_payments({"p1": {"status": "completed"}}) == {}


def test_empty():
    assert get_failed_payments({}) == {}


def test_case_sensitive():
    assert get_failed_payments({"p1": {"status": "FAILED"}}) == {}


def test_all_failed():
    payments = {"p1": {"status": "failed"}, "p2": {"status": "failed"}}
    assert get_failed_payments(payments) == payments


def test_missing_status_raises():
    with pytest.raises(KeyError):
        get_failed_payments({"p1": {}})
