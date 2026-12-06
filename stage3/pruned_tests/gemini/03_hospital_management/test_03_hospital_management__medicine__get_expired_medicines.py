import datetime
import pytest
from medicine import get_expired_medicines


def test_get_expired_medicines_mixed():
    today = datetime.date(2026, 6, 15)
    inventory = {
        "M1": {"name": "OldMed", "expiry_date": datetime.date(2026, 6, 14)},
        "M2": {"name": "TodayMed", "expiry_date": datetime.date(2026, 6, 15)},
        "M3": {"name": "FreshMed", "expiry_date": datetime.date(2026, 7, 1)},
    }
    expired = get_expired_medicines(inventory, today)
    assert expired == {"M1": inventory["M1"]}


def test_get_expired_medicines_none_expired():
    today = datetime.date(2026, 6, 15)
    inventory = {
        "M1": {"expiry_date": datetime.date(2026, 6, 15)},
        "M2": {"expiry_date": datetime.date(2027, 1, 1)},
    }
    assert get_expired_medicines(inventory, today) == {}


def test_get_expired_medicines_all_expired():
    today = datetime.date(2026, 6, 15)
    inventory = {
        "M1": {"expiry_date": datetime.date(2025, 1, 1)},
        "M2": {"expiry_date": datetime.date(2026, 6, 1)},
    }
    assert get_expired_medicines(inventory, today) == inventory


def test_get_expired_medicines_empty_inventory():
    assert get_expired_medicines({}, datetime.date(2026, 6, 15)) == {}
