import pytest
from datetime import date
from medicine import get_expired_medicines


TODAY = date(2026, 6, 1)


def _inv():
    return {
        "M1": {"name": "A", "expiry_date": date(2026, 1, 1)},
        "M2": {"name": "B", "expiry_date": date(2027, 1, 1)},
        "M3": {"name": "C", "expiry_date": date(2026, 5, 31)},
        "M4": {"name": "D", "expiry_date": TODAY},
    }


def test_returns_expired_only():
    assert set(get_expired_medicines(_inv(), TODAY)) == {"M1", "M3"}


def test_expiring_today_not_expired():
    assert "M4" not in get_expired_medicines(_inv(), TODAY)


def test_future_expiry_not_included():
    assert "M2" not in get_expired_medicines(_inv(), TODAY)


def test_none_expired():
    assert get_expired_medicines(_inv(), date(2000, 1, 1)) == {}


def test_all_expired():
    assert set(get_expired_medicines(_inv(), date(2030, 1, 1))) == {"M1", "M2", "M3", "M4"}


def test_empty_inventory():
    assert get_expired_medicines({}, TODAY) == {}


def test_iso_string_dates():
    inv = {"M1": {"expiry_date": "2025-12-31"}, "M2": {"expiry_date": "2026-12-31"}}
    assert set(get_expired_medicines(inv, "2026-06-01")) == {"M1"}


def test_returned_values_are_original():
    inv = _inv()
    assert get_expired_medicines(inv, TODAY)["M1"] is inv["M1"]


def test_missing_expiry_key_raises():
    with pytest.raises(KeyError):
        get_expired_medicines({"M1": {}}, TODAY)


def test_mismatched_types_raise():
    with pytest.raises(TypeError):
        get_expired_medicines({"M1": {"expiry_date": "2025-01-01"}}, TODAY)
