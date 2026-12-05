import pytest
from rider import deactivate_rider


@pytest.fixture
def riders():
    return {
        "U1": {"name": "Alice", "active": True, "wallet_balance": 100},
        "U2": {"name": "Bob", "active": True, "wallet_balance": 0},
    }


def test_deactivate_existing_rider_returns_success(riders):
    assert deactivate_rider(riders, "U1") == (True, "Rider deactivated")


def test_deactivate_sets_active_false(riders):
    deactivate_rider(riders, "U1")
    assert riders["U1"]["active"] is False


def test_deactivate_keeps_other_fields(riders):
    deactivate_rider(riders, "U1")
    assert riders["U1"]["name"] == "Alice"
    assert riders["U1"]["wallet_balance"] == 100


def test_deactivate_does_not_affect_other_riders(riders):
    deactivate_rider(riders, "U1")
    assert riders["U2"]["active"] is True


def test_deactivate_already_inactive_rider(riders):
    riders["U1"]["active"] = False
    assert deactivate_rider(riders, "U1") == (True, "Rider deactivated")
    assert riders["U1"]["active"] is False


def test_deactivate_rider_without_active_key():
    riders = {"U1": {}}
    assert deactivate_rider(riders, "U1")[0] is True
    assert riders["U1"] == {"active": False}


def test_deactivate_unknown_rider_returns_failure(riders):
    assert deactivate_rider(riders, "X") == (False, "Rider not found")


def test_deactivate_unknown_rider_does_not_modify(riders):
    snapshot = {k: dict(v) for k, v in riders.items()}
    deactivate_rider(riders, "X")
    assert riders == snapshot


def test_deactivate_empty_riders():
    assert deactivate_rider({}, "U1") == (False, "Rider not found")


def test_deactivate_none_id(riders):
    assert deactivate_rider(riders, None) == (False, "Rider not found")


def test_deactivate_none_riders_raises_type_error():
    with pytest.raises(TypeError):
        deactivate_rider(None, "U1")


def test_deactivate_unhashable_id_raises_type_error(riders):
    with pytest.raises(TypeError):
        deactivate_rider(riders, ["U1"])
