from datetime import date

import pytest
from medicine import is_expired


@pytest.fixture
def inventory():
    return {
        "M1": {"name": "Paracetamol", "stock": 100, "expiry_date": date(2024, 1, 1)},
        "M2": {"name": "Insulin", "stock": 10, "expiry_date": date(2026, 6, 30)},
    }


def test_expired_medicine_returns_true(inventory):
    assert is_expired(inventory, "M1", date(2024, 6, 1)) is True


def test_not_expired_medicine_returns_false(inventory):
    assert is_expired(inventory, "M2", date(2024, 6, 1)) is False


def test_expiry_on_today_is_not_expired(inventory):
    assert is_expired(inventory, "M1", date(2024, 1, 1)) is False


def test_one_day_after_expiry_is_expired(inventory):
    assert is_expired(inventory, "M1", date(2024, 1, 2)) is True


def test_one_day_before_expiry_is_not_expired(inventory):
    assert is_expired(inventory, "M1", date(2023, 12, 31)) is False


def test_iso_string_dates():
    inventory = {"M1": {"expiry_date": "2024-01-01"}}
    assert is_expired(inventory, "M1", "2024-02-01") is True
    assert is_expired(inventory, "M1", "2023-12-01") is False
    assert is_expired(inventory, "M1", "2024-01-01") is False


def test_unknown_medicine_returns_false(inventory):
    assert is_expired(inventory, "M99", date(2030, 1, 1)) is False


def test_empty_inventory_returns_false():
    assert is_expired({}, "M1", date(2024, 1, 1)) is False


def test_none_med_id_returns_false(inventory):
    assert is_expired(inventory, None, date(2024, 1, 1)) is False


def test_does_not_modify_inventory(inventory):
    before = {k: dict(v) for k, v in inventory.items()}
    is_expired(inventory, "M1", date(2024, 6, 1))
    assert inventory == before


def test_missing_expiry_key_raises_key_error():
    with pytest.raises(KeyError):
        is_expired({"M1": {"stock": 1}}, "M1", date(2024, 1, 1))


def test_mismatched_date_types_raise_type_error(inventory):
    with pytest.raises(TypeError):
        is_expired(inventory, "M1", "2024-06-01")


def test_none_today_raises_type_error(inventory):
    with pytest.raises(TypeError):
        is_expired(inventory, "M1", None)
