import pytest
from delivery import assign_courier


def _couriers():
    return {
        "C1": {"active": True, "zones": ["dhaka", "sylhet"], "current_load": 3},
        "C2": {"active": True, "zones": ["dhaka"], "current_load": 1},
        "C3": {"active": False, "zones": ["dhaka", "chittagong"], "current_load": 0},
        "C4": {"active": True, "zones": ["chittagong"], "current_load": 5},
    }


def test_assigns_least_loaded():
    couriers = _couriers()
    assert assign_courier(couriers, "O1", "dhaka") == ("C2", "Assigned to courier C2")
    assert couriers["C2"]["current_load"] == 2


def test_inactive_courier_skipped():
    couriers = _couriers()
    cid, _ = assign_courier(couriers, "O1", "chittagong")
    assert cid == "C4"
    assert couriers["C3"]["current_load"] == 0


def test_single_eligible_courier():
    couriers = _couriers()
    assert assign_courier(couriers, "O1", "sylhet") == ("C1", "Assigned to courier C1")
    assert couriers["C1"]["current_load"] == 4


def test_no_courier_for_zone():
    couriers = _couriers()
    assert assign_courier(couriers, "O1", "international") == (None, "No courier available for this zone")


def test_only_inactive_couriers_for_zone():
    couriers = {"C1": {"active": False, "zones": ["x"], "current_load": 0}}
    assert assign_courier(couriers, "O1", "x") == (None, "No courier available for this zone")


def test_empty_couriers():
    assert assign_courier({}, "O1", "dhaka") == (None, "No courier available for this zone")


def test_load_balancing_over_multiple_orders():
    couriers = {
        "A": {"active": True, "zones": ["z"], "current_load": 0},
        "B": {"active": True, "zones": ["z"], "current_load": 0},
    }
    for i in range(4):
        assign_courier(couriers, f"O{i}", "z")
    assert couriers["A"]["current_load"] == 2
    assert couriers["B"]["current_load"] == 2


def test_tie_picks_first_in_order():
    couriers = {
        "A": {"active": True, "zones": ["z"], "current_load": 1},
        "B": {"active": True, "zones": ["z"], "current_load": 1},
    }
    assert assign_courier(couriers, "O1", "z")[0] == "A"


def test_only_chosen_load_changes():
    couriers = _couriers()
    assign_courier(couriers, "O1", "dhaka")
    assert couriers["C1"]["current_load"] == 3
    assert couriers["C4"]["current_load"] == 5


def test_zone_case_sensitive():
    assert assign_courier(_couriers(), "O1", "Dhaka")[0] is None


def test_zones_as_string_substring_match():
    couriers = {"A": {"active": True, "zones": "dhaka", "current_load": 0}}
    assert assign_courier(couriers, "O1", "dha")[0] == "A"


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        assign_courier({"A": {"zones": ["z"], "current_load": 0}}, "O1", "z")


def test_none_couriers_raises():
    with pytest.raises(AttributeError):
        assign_courier(None, "O1", "z")
