import pytest
from delivery import get_delivery_by_order


def test_returns_matching_delivery():
    deliveries = {"D1": {"order_id": "O1", "status": "dispatched"}}
    did, d = get_delivery_by_order(deliveries, "O1")
    assert did == "D1"
    assert d == {"order_id": "O1", "status": "dispatched"}


def test_returns_same_dict_object():
    record = {"order_id": "O1"}
    deliveries = {"D1": record}
    _, d = get_delivery_by_order(deliveries, "O1")
    assert d is record


def test_returns_correct_among_many():
    deliveries = {
        "D1": {"order_id": "O1"},
        "D2": {"order_id": "O2"},
        "D3": {"order_id": "O3"},
    }
    assert get_delivery_by_order(deliveries, "O2") == ("D2", {"order_id": "O2"})


def test_returns_first_match_when_duplicates():
    deliveries = {"D1": {"order_id": "O1", "n": 1}, "D2": {"order_id": "O1", "n": 2}}
    did, d = get_delivery_by_order(deliveries, "O1")
    assert did == "D1"
    assert d["n"] == 1


def test_not_found_returns_none_tuple():
    deliveries = {"D1": {"order_id": "O1"}}
    assert get_delivery_by_order(deliveries, "O99") == (None, None)


def test_empty_deliveries():
    assert get_delivery_by_order({}, "O1") == (None, None)


def test_record_missing_order_id_is_skipped():
    deliveries = {"D1": {"status": "x"}, "D2": {"order_id": "O1"}}
    assert get_delivery_by_order(deliveries, "O1") == ("D2", {"order_id": "O1"})


def test_none_order_id_matches_record_without_order_id():
    deliveries = {"D1": {"status": "x"}}
    assert get_delivery_by_order(deliveries, None) == ("D1", {"status": "x"})


def test_type_sensitive_matching():
    deliveries = {"D1": {"order_id": 1}}
    assert get_delivery_by_order(deliveries, "1") == (None, None)
    assert get_delivery_by_order(deliveries, 1) == ("D1", {"order_id": 1})


def test_does_not_mutate_input():
    deliveries = {"D1": {"order_id": "O1"}}
    get_delivery_by_order(deliveries, "O1")
    assert deliveries == {"D1": {"order_id": "O1"}}


def test_none_deliveries_raises():
    with pytest.raises(AttributeError):
        get_delivery_by_order(None, "O1")


def test_non_dict_record_raises():
    with pytest.raises(AttributeError):
        get_delivery_by_order({"D1": "not a dict"}, "O1")
