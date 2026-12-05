from datetime import date
import pytest
from delivery import schedule_pickup


def test_schedule_pickup_success_empty_dict():
    pickups = {}
    ok, msg = schedule_pickup(pickups, "P1", "S1", "2026-12-10", 5)
    assert ok is True
    assert msg == "Pickup scheduled"
    assert pickups == {
        "P1": {
            "seller_id": "S1",
            "date": "2026-12-10",
            "items_count": 5,
            "status": "scheduled",
        }
    }


def test_schedule_pickup_preserves_existing_pickups():
    existing = {
        "seller_id": "S0",
        "date": "2026-12-09",
        "items_count": 2,
        "status": "completed",
    }
    pickups = {"P0": existing}
    ok, msg = schedule_pickup(pickups, "P1", "S1", "2026-12-10", 3)
    assert (ok, msg) == (True, "Pickup scheduled")
    assert pickups["P0"] == existing
    assert pickups["P1"]["status"] == "scheduled"
    assert len(pickups) == 2


def test_schedule_pickup_multiple_sequential():
    pickups = {}
    assert schedule_pickup(pickups, "P1", "S1", "2026-12-10", 2) == (True, "Pickup scheduled")
    assert schedule_pickup(pickups, "P2", "S2", "2026-12-11", 4) == (True, "Pickup scheduled")
    assert set(pickups.keys()) == {"P1", "P2"}


def test_schedule_pickup_minimum_items_count():
    pickups = {}
    ok, msg = schedule_pickup(pickups, "P1", "S1", "2026-12-10", 1)
    assert (ok, msg) == (True, "Pickup scheduled")
    assert pickups["P1"]["items_count"] == 1


def test_schedule_pickup_duplicate_id():
    original = {
        "seller_id": "S1",
        "date": "2026-12-10",
        "items_count": 3,
        "status": "scheduled",
    }
    pickups = {"P1": original.copy()}
    ok, msg = schedule_pickup(pickups, "P1", "S2", "2026-12-12", 10)
    assert (ok, msg) == (False, "Pickup ID exists")
    assert pickups["P1"] == original


def test_schedule_pickup_duplicate_id_checked_before_items_count():
    pickups = {
        "P1": {
            "seller_id": "S1",
            "date": "2026-12-10",
            "items_count": 3,
            "status": "scheduled",
        }
    }
    ok, msg = schedule_pickup(pickups, "P1", "S2", "2026-12-12", 0)
    assert (ok, msg) == (False, "Pickup ID exists")


def test_schedule_pickup_zero_items():
    pickups = {}
    ok, msg = schedule_pickup(pickups, "P1", "S1", "2026-12-10", 0)
    assert (ok, msg) == (False, "No items to pick up")
    assert pickups == {}


def test_schedule_pickup_negative_items():
    pickups = {}
    ok, msg = schedule_pickup(pickups, "P1", "S1", "2026-12-10", -5)
    assert (ok, msg) == (False, "No items to pick up")
    assert pickups == {}


def test_schedule_pickup_with_date_object_and_int_id():
    pickups = {}
    pickup_day = date(2026, 12, 15)
    ok, msg = schedule_pickup(pickups, 101, 42, pickup_day, 7)
    assert (ok, msg) == (True, "Pickup scheduled")
    assert pickups[101] == {
        "seller_id": 42,
        "date": pickup_day,
        "items_count": 7,
        "status": "scheduled",
    }


def test_schedule_pickup_float_items_count():
    pickups = {}
    assert schedule_pickup(pickups, "P1", "S1", "2026-12-10", 0.0) == (False, "No items to pick up")
    assert schedule_pickup(pickups, "P2", "S1", "2026-12-10", 0.5) == (True, "Pickup scheduled")
    assert pickups["P2"]["items_count"] == 0.5


def test_schedule_pickup_invalid_items_count_type():
    pickups = {}
    with pytest.raises(TypeError):
        schedule_pickup(pickups, "P1", "S1", "2026-12-10", "5")
    with pytest.raises(TypeError):
        schedule_pickup(pickups, "P1", "S1", "2026-12-10", None)


def test_schedule_pickup_invalid_pickups_container():
    with pytest.raises(TypeError):
        schedule_pickup(None, "P1", "S1", "2026-12-10", 2)


def test_schedule_pickup_unhashable_pickup_id():
    pickups = {}
    with pytest.raises(TypeError):
        schedule_pickup(pickups, ["P1"], "S1", "2026-12-10", 2)
