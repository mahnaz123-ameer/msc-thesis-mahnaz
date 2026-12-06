import pytest
from delivery import get_delivery_by_order


def test_single_matching_delivery():
    deliveries = {
        "del_1": {"order_id": "ord_100", "status": "shipped"},
    }
    did, record = get_delivery_by_order(deliveries, "ord_100")
    assert did == "del_1"
    assert record == {"order_id": "ord_100", "status": "shipped"}


def test_multiple_deliveries_match_middle():
    deliveries = {
        "del_1": {"order_id": 1, "status": "delivered"},
        "del_2": {"order_id": 2, "status": "in_transit"},
        "del_3": {"order_id": 3, "status": "pending"},
    }
    did, record = get_delivery_by_order(deliveries, 2)
    assert did == "del_2"
    assert record == {"order_id": 2, "status": "in_transit"}


def test_order_not_found_returns_none_tuple():
    deliveries = {
        "del_1": {"order_id": "ord_1"},
        "del_2": {"order_id": "ord_2"},
    }
    result = get_delivery_by_order(deliveries, "ord_999")
    assert result == (None, None)


def test_empty_deliveries_returns_none_tuple():
    assert get_delivery_by_order({}, "ord_1") == (None, None)


def test_delivery_missing_order_id_key_is_skipped():
    deliveries = {
        "del_1": {"status": "pending"},
        "del_2": {"order_id": "ord_2", "status": "shipped"},
    }
    did, record = get_delivery_by_order(deliveries, "ord_2")
    assert did == "del_2"
    assert record == {"order_id": "ord_2", "status": "shipped"}


def test_none_order_id_matches_missing_order_id():
    deliveries = {
        "del_1": {"order_id": "ord_1"},
        "del_2": {"status": "unknown"},
    }
    did, record = get_delivery_by_order(deliveries, None)
    assert did == "del_2"
    assert record == {"status": "unknown"}


def test_duplicate_order_id_returns_first_match():
    deliveries = {
        "del_1": {"order_id": "ord_1", "attempt": 1},
        "del_2": {"order_id": "ord_1", "attempt": 2},
    }
    did, record = get_delivery_by_order(deliveries, "ord_1")
    assert did == "del_1"
    assert record == {"order_id": "ord_1", "attempt": 1}


def test_falsy_order_ids_zero_and_empty_string():
    deliveries = {
        "del_zero": {"order_id": 0},
        "del_empty": {"order_id": ""},
    }
    assert get_delivery_by_order(deliveries, 0) == ("del_zero", {"order_id": 0})
    assert get_delivery_by_order(deliveries, "") == ("del_empty", {"order_id": ""})


def test_order_id_type_mismatch_does_not_match():
    deliveries = {
        "del_1": {"order_id": 101},
    }
    assert get_delivery_by_order(deliveries, "101") == (None, None)


def test_invalid_deliveries_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_delivery_by_order(None, "ord_1")


def test_invalid_deliveries_non_mapping_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_delivery_by_order([{"order_id": "ord_1"}], "ord_1")


def test_invalid_delivery_entry_not_dict_raises_attribute_error():
    deliveries = {
        "del_1": "invalid_record",
    }
    with pytest.raises(AttributeError):
        get_delivery_by_order(deliveries, "ord_1")
