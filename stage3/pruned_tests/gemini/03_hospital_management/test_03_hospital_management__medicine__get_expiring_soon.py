import datetime
import pytest
from medicine import get_expiring_soon


def test_get_expiring_soon_with_timedelta_boundaries():
    today = datetime.timedelta(days=100)
    inventory = {
        "PAST": {"expiry_date": datetime.timedelta(days=99)},
        "TODAY": {"expiry_date": datetime.timedelta(days=100)},
        "WITHIN": {"expiry_date": datetime.timedelta(days=115)},
        "AT_THRESHOLD": {"expiry_date": datetime.timedelta(days=130)},
        "BEYOND": {"expiry_date": datetime.timedelta(days=131)},
    }
    result = get_expiring_soon(inventory, today)
    assert set(result.keys()) == {"TODAY", "WITHIN", "AT_THRESHOLD"}


def test_get_expiring_soon_custom_threshold():
    today = datetime.timedelta(days=10)
    inventory = {
        "M1": {"expiry_date": datetime.timedelta(days=15)},
        "M2": {"expiry_date": datetime.timedelta(days=16)},
    }
    result = get_expiring_soon(inventory, today, days_threshold=5)
    assert list(result.keys()) == ["M1"]


def test_get_expiring_soon_date_objects_without_days_attr():
    today = datetime.date(2026, 6, 1)
    inventory = {
        "M1": {"expiry_date": datetime.date(2026, 6, 10)},
        "M2": {"expiry_date": datetime.date(2026, 12, 1)},
    }
    # datetime.date lacks .days, so days_left defaults to 0 (0 <= 0 <= 30)
    result = get_expiring_soon(inventory, today, days_threshold=30)
    assert set(result.keys()) == {"M1", "M2"}


def test_get_expiring_soon_negative_threshold():
    today = datetime.timedelta(days=10)
    inventory = {"M1": {"expiry_date": datetime.timedelta(days=10)}}
    assert get_expiring_soon(inventory, today, days_threshold=-1) == {}


def test_get_expiring_soon_empty_inventory():
    assert get_expiring_soon({}, datetime.timedelta(days=10)) == {}
