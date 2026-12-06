import pytest
from delivery import schedule_pickup


def test_schedule_success():
    pickups = {}
    ok, msg = schedule_pickup(pickups, "P1", "S1", "2024-01-01", 5)
    assert ok is True
    assert msg == "Pickup scheduled"
    assert pickups["P1"] == {
        "seller_id": "S1", "date": "2024-01-01",
        "items_count": 5, "status": "scheduled",
    }


def test_duplicate_id_rejected():
    pickups = {"P1": {"status": "scheduled"}}
    ok, msg = schedule_pickup(pickups, "P1", "S2", "2024-01-02", 3)
    assert ok is False
    assert msg == "Pickup ID exists"
    assert pickups["P1"] == {"status": "scheduled"}


def test_zero_items_rejected():
    pickups = {}
    assert schedule_pickup(pickups, "P1", "S1", "d", 0) == (False, "No items to pick up")
    assert pickups == {}


def test_negative_items_rejected():
    pickups = {}
    assert schedule_pickup(pickups, "P1", "S1", "d", -3) == (False, "No items to pick up")
    assert "P1" not in pickups


def test_one_item_allowed():
    pickups = {}
    assert schedule_pickup(pickups, "P1", "S1", "d", 1) == (True, "Pickup scheduled")
    assert pickups["P1"]["items_count"] == 1


def test_duplicate_check_before_items_check():
    pickups = {"P1": {}}
    assert schedule_pickup(pickups, "P1", "S1", "d", 0) == (False, "Pickup ID exists")


def test_multiple_pickups():
    pickups = {}
    schedule_pickup(pickups, "P1", "S1", "d1", 2)
    schedule_pickup(pickups, "P2", "S2", "d2", 4)
    assert set(pickups) == {"P1", "P2"}
    assert pickups["P2"]["seller_id"] == "S2"


def test_float_items_count():
    pickups = {}
    ok, _ = schedule_pickup(pickups, "P1", "S1", "d", 0.5)
    assert ok is True


def test_none_items_count_raises():
    with pytest.raises(TypeError):
        schedule_pickup({}, "P1", "S1", "d", None)


def test_string_items_count_raises():
    with pytest.raises(TypeError):
        schedule_pickup({}, "P1", "S1", "d", "5")


def test_none_pickups_raises():
    with pytest.raises(TypeError):
        schedule_pickup(None, "P1", "S1", "d", 5)
