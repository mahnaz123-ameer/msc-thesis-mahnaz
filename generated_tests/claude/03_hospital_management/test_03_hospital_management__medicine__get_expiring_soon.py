import pytest
from datetime import date, timedelta
from medicine import get_expiring_soon


def test_empty_inventory():
    assert get_expiring_soon({}, date(2026, 1, 1)) == {}


def test_date_objects_all_included_due_to_days_check():
    # date objects have no 'days' attribute, so days_left defaults to 0
    today = date(2026, 1, 1)
    inv = {
        "M1": {"expiry_date": date(2026, 1, 10)},
        "M2": {"expiry_date": date(2030, 1, 1)},
        "M3": {"expiry_date": date(2020, 1, 1)},
    }
    assert set(get_expiring_soon(inv, today)) == {"M1", "M2", "M3"}


def test_timedelta_expiry_within_threshold():
    inv = {"M1": {"expiry_date": timedelta(days=20)}}
    assert set(get_expiring_soon(inv, timedelta(days=0))) == {"M1"}


def test_timedelta_expiry_beyond_threshold():
    inv = {"M1": {"expiry_date": timedelta(days=45)}}
    assert get_expiring_soon(inv, timedelta(days=0)) == {}


def test_timedelta_expiry_at_threshold_boundary():
    inv = {"M1": {"expiry_date": timedelta(days=30)}}
    assert "M1" in get_expiring_soon(inv, timedelta(days=0))


def test_timedelta_already_expired_excluded():
    inv = {"M1": {"expiry_date": timedelta(days=5)}}
    assert get_expiring_soon(inv, timedelta(days=10)) == {}


def test_timedelta_expiring_today_included():
    inv = {"M1": {"expiry_date": timedelta(days=10)}}
    assert "M1" in get_expiring_soon(inv, timedelta(days=10))


def test_custom_threshold():
    inv = {"M1": {"expiry_date": timedelta(days=10)}, "M2": {"expiry_date": timedelta(days=3)}}
    assert set(get_expiring_soon(inv, timedelta(0), days_threshold=5)) == {"M2"}


def test_zero_threshold():
    inv = {"M1": {"expiry_date": timedelta(days=0)}, "M2": {"expiry_date": timedelta(days=1)}}
    assert set(get_expiring_soon(inv, timedelta(0), days_threshold=0)) == {"M1"}


def test_negative_threshold_excludes_everything():
    inv = {"M1": {"expiry_date": date(2026, 1, 1)}}
    assert get_expiring_soon(inv, date(2026, 1, 1), days_threshold=-1) == {}


def test_string_dates_included_as_zero_days():
    inv = {"M1": {"expiry_date": "2026-01-01"}}
    assert "M1" in get_expiring_soon(inv, "2025-01-01")


def test_returned_values_are_original():
    inv = {"M1": {"expiry_date": timedelta(days=1)}}
    assert get_expiring_soon(inv, timedelta(0))["M1"] is inv["M1"]


def test_missing_expiry_key_raises():
    with pytest.raises(KeyError):
        get_expiring_soon({"M1": {}}, date(2026, 1, 1))
