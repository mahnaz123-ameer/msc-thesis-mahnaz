import pytest
from delivery import assign_courier


def test_assign_single_available_courier():
    couriers = {
        "c1": {"active": True, "zones": ["north", "central"], "current_load": 2},
    }

    cid, msg = assign_courier(couriers, "order-1", "north")

    assert cid == "c1"
    assert msg == "Assigned to courier c1"
    assert couriers["c1"]["current_load"] == 3


def test_assign_picks_courier_with_lowest_load():
    couriers = {
        "c1": {"active": True, "zones": ["east"], "current_load": 5},
        "c2": {"active": True, "zones": ["east"], "current_load": 1},
        "c3": {"active": True, "zones": ["east"], "current_load": 3},
    }

    cid, msg = assign_courier(couriers, 101, "east")

    assert cid == "c2"
    assert msg == "Assigned to courier c2"
    assert couriers["c1"]["current_load"] == 5
    assert couriers["c2"]["current_load"] == 2
    assert couriers["c3"]["current_load"] == 3


def test_assign_skips_inactive_courier_even_with_lower_load():
    couriers = {
        "c1": {"active": False, "zones": ["west"], "current_load": 0},
        "c2": {"active": True, "zones": ["west"], "current_load": 4},
    }

    cid, msg = assign_courier(couriers, "order-2", "west")

    assert cid == "c2"
    assert msg == "Assigned to courier c2"
    assert couriers["c1"]["current_load"] == 0
    assert couriers["c2"]["current_load"] == 5


def test_assign_skips_courier_not_in_zone():
    couriers = {
        "c1": {"active": True, "zones": ["north"], "current_load": 0},
        "c2": {"active": True, "zones": ["south"], "current_load": 3},
    }

    cid, msg = assign_courier(couriers, "order-3", "south")

    assert cid == "c2"
    assert msg == "Assigned to courier c2"
    assert couriers["c1"]["current_load"] == 0
    assert couriers["c2"]["current_load"] == 4


def test_sequential_assignments_balance_load():
    couriers = {
        "c1": {"active": True, "zones": ["central"], "current_load": 0},
        "c2": {"active": True, "zones": ["central"], "current_load": 1},
    }

    first_id, _ = assign_courier(couriers, "o1", "central")
    second_id, _ = assign_courier(couriers, "o2", "central")
    third_id, _ = assign_courier(couriers, "o3", "central")

    assert first_id == "c1"
    assert second_id == "c1"
    assert third_id == "c2"
    assert couriers["c1"]["current_load"] == 2
    assert couriers["c2"]["current_load"] == 2


def test_tie_in_current_load_selects_first_courier():
    couriers = {
        "c1": {"active": True, "zones": ["north"], "current_load": 2},
        "c2": {"active": True, "zones": ["north"], "current_load": 2},
    }

    cid, msg = assign_courier(couriers, "o-tie", "north")

    assert cid == "c1"
    assert msg == "Assigned to courier c1"
    assert couriers["c1"]["current_load"] == 3
    assert couriers["c2"]["current_load"] == 2


def test_empty_couriers_returns_none():
    couriers = {}

    cid, msg = assign_courier(couriers, "order-4", "north")

    assert cid is None
    assert msg == "No courier available for this zone"


def test_no_active_couriers_returns_none_and_does_not_mutate():
    couriers = {
        "c1": {"active": False, "zones": ["north"], "current_load": 1},
        "c2": {"active": False, "zones": ["north"], "current_load": 0},
    }

    cid, msg = assign_courier(couriers, "order-5", "north")

    assert cid is None
    assert msg == "No courier available for this zone"
    assert couriers["c1"]["current_load"] == 1
    assert couriers["c2"]["current_load"] == 0


def test_no_courier_for_zone_returns_none_and_does_not_mutate():
    couriers = {
        "c1": {"active": True, "zones": ["east"], "current_load": 1},
        "c2": {"active": True, "zones": ["west"], "current_load": 0},
    }

    cid, msg = assign_courier(couriers, "order-6", "south")

    assert cid is None
    assert msg == "No courier available for this zone"
    assert couriers["c1"]["current_load"] == 1
    assert couriers["c2"]["current_load"] == 0


def test_zones_as_set_and_tuple_supported():
    couriers = {
        "c1": {"active": True, "zones": {"alpha", "beta"}, "current_load": 2},
        "c2": {"active": True, "zones": ("beta", "gamma"), "current_load": 1},
    }

    cid, msg = assign_courier(couriers, "order-7", "beta")

    assert cid == "c2"
    assert msg == "Assigned to courier c2"
    assert couriers["c2"]["current_load"] == 2


def test_negative_and_zero_load_supported():
    couriers = {
        "c1": {"active": True, "zones": ["z1"], "current_load": 0},
        "c2": {"active": True, "zones": ["z1"], "current_load": -1},
    }

    cid, msg = assign_courier(couriers, None, "z1")

    assert cid == "c2"
    assert msg == "Assigned to courier c2"
    assert couriers["c2"]["current_load"] == 0


def test_empty_string_or_none_zone():
    couriers = {
        "c1": {"active": True, "zones": [""], "current_load": 0},
    }

    cid_empty, _ = assign_courier(couriers, "o1", "")
    cid_none, msg_none = assign_courier(couriers, "o2", None)

    assert cid_empty == "c1"
    assert cid_none is None
    assert msg_none == "No courier available for this zone"


@pytest.mark.parametrize("invalid_couriers", [None, [], "not-a-dict", 123])
def test_invalid_couriers_container_raises_attribute_error(invalid_couriers):
    with pytest.raises(AttributeError):
        assign_courier(invalid_couriers, "order-8", "north")


def test_missing_active_key_raises_key_error():
    couriers = {
        "c1": {"zones": ["north"], "current_load": 0},
    }

    with pytest.raises(KeyError):
        assign_courier(couriers, "order-9", "north")


def test_missing_zones_key_on_active_courier_raises_key_error():
    couriers = {
        "c1": {"active": True, "current_load": 0},
    }

    with pytest.raises(KeyError):
        assign_courier(couriers, "order-10", "north")


def test_missing_current_load_key_on_eligible_courier_raises_key_error():
    couriers = {
        "c1": {"active": True, "zones": ["north"]},
    }

    with pytest.raises(KeyError):
        assign_courier(couriers, "order-11", "north")


def test_non_subscriptable_courier_info_raises_type_error():
    couriers = {
        "c1": None,
    }

    with pytest.raises(TypeError):
        assign_courier(couriers, "order-12", "north")


def test_non_iterable_zones_raises_type_error():
    couriers = {
        "c1": {"active": True, "zones": None, "current_load": 0},
    }

    with pytest.raises(TypeError):
        assign_courier(couriers, "order-13", "north")


def test_non_numeric_current_load_raises_type_error():
    couriers = {
        "c1": {"active": True, "zones": ["north"], "current_load": "zero"},
    }

    with pytest.raises(TypeError):
        assign_courier(couriers, "order-14", "north")


def test_incomparable_current_loads_raises_type_error():
    couriers = {
        "c1": {"active": True, "zones": ["north"], "current_load": 1},
        "c2": {"active": True, "zones": ["north"], "current_load": "2"},
    }

    with pytest.raises(TypeError):
        assign_courier(couriers, "order-15", "north")
