import pytest
from delivery import calculate_courier_efficiency


def test_all_deliveries_delivered():
    couriers = {"c1": {"name": "Alice"}}
    deliveries = {
        "d1": {"courier_id": "c1", "status": "delivered"},
        "d2": {"courier_id": "c1", "status": "delivered"},
        "d3": {"courier_id": "c1", "status": "delivered"},
    }
    assert calculate_courier_efficiency(couriers, deliveries, "c1") == 100.0


def test_partial_deliveries_delivered():
    couriers = {"c1": {"name": "Alice"}}
    deliveries = {
        "d1": {"courier_id": "c1", "status": "delivered"},
        "d2": {"courier_id": "c1", "status": "failed"},
        "d3": {"courier_id": "c1", "status": "delivered"},
        "d4": {"courier_id": "c1", "status": "in_transit"},
    }
    assert calculate_courier_efficiency(couriers, deliveries, "c1") == 50.0


def test_no_deliveries_delivered():
    couriers = {"c1": {"name": "Alice"}}
    deliveries = {
        "d1": {"courier_id": "c1", "status": "pending"},
        "d2": {"courier_id": "c1", "status": "failed"},
        "d3": {"courier_id": "c1", "status": "cancelled"},
    }
    assert calculate_courier_efficiency(couriers, deliveries, "c1") == 0.0


def test_rounding_two_decimal_places():
    couriers = {"c1": {"name": "Alice"}}
    deliveries_one_third = {
        "d1": {"courier_id": "c1", "status": "delivered"},
        "d2": {"courier_id": "c1", "status": "failed"},
        "d3": {"courier_id": "c1", "status": "failed"},
    }
    assert calculate_courier_efficiency(couriers, deliveries_one_third, "c1") == 33.33

    deliveries_two_thirds = {
        "d1": {"courier_id": "c1", "status": "delivered"},
        "d2": {"courier_id": "c1", "status": "delivered"},
        "d3": {"courier_id": "c1", "status": "failed"},
    }
    assert calculate_courier_efficiency(couriers, deliveries_two_thirds, "c1") == 66.67


def test_filters_by_courier_id():
    couriers = {"c1": {"name": "Alice"}, "c2": {"name": "Bob"}}
    deliveries = {
        "d1": {"courier_id": "c1", "status": "delivered"},
        "d2": {"courier_id": "c1", "status": "failed"},
        "d3": {"courier_id": "c2", "status": "delivered"},
        "d4": {"courier_id": "c2", "status": "delivered"},
    }
    assert calculate_courier_efficiency(couriers, deliveries, "c1") == 50.0
    assert calculate_courier_efficiency(couriers, deliveries, "c2") == 100.0


def test_empty_deliveries():
    couriers = {"c1": {"name": "Alice"}}
    result = calculate_courier_efficiency(couriers, {}, "c1")
    assert result == 0.0
    assert isinstance(result, float)


def test_courier_with_no_matching_deliveries():
    couriers = {"c1": {"name": "Alice"}, "c2": {"name": "Bob"}}
    deliveries = {
        "d1": {"courier_id": "c2", "status": "delivered"},
        "d2": {"courier_id": "c2", "status": "failed"},
    }
    assert calculate_courier_efficiency(couriers, deliveries, "c1") == 0.0


def test_single_delivery_delivered():
    deliveries = {"d1": {"courier_id": "c1", "status": "delivered"}}
    assert calculate_courier_efficiency({}, deliveries, "c1") == 100.0


def test_single_delivery_not_delivered():
    deliveries = {"d1": {"courier_id": "c1", "status": "pending"}}
    assert calculate_courier_efficiency({}, deliveries, "c1") == 0.0


def test_unused_couriers_argument():
    deliveries = {"d1": {"courier_id": "c1", "status": "delivered"}}
    assert calculate_courier_efficiency(None, deliveries, "c1") == 100.0


def test_status_is_case_sensitive():
    deliveries = {
        "d1": {"courier_id": "c1", "status": "Delivered"},
        "d2": {"courier_id": "c1", "status": "DELIVERED"},
        "d3": {"courier_id": "c1", "status": "delivered"},
    }
    assert calculate_courier_efficiency({}, deliveries, "c1") == 33.33


def test_courier_id_none_matches_missing_or_none_courier_id():
    deliveries = {
        "d1": {"courier_id": None, "status": "delivered"},
        "d2": {"status": "failed"},
        "d3": {"courier_id": "c1", "status": "delivered"},
    }
    assert calculate_courier_efficiency({}, deliveries, None) == 50.0


def test_integer_courier_id():
    deliveries = {
        "d1": {"courier_id": 101, "status": "delivered"},
        "d2": {"courier_id": 101, "status": "delivered"},
        "d3": {"courier_id": "101", "status": "failed"},
    }
    assert calculate_courier_efficiency({}, deliveries, 101) == 100.0


def test_missing_status_key_raises_key_error():
    deliveries = {
        "d1": {"courier_id": "c1"},
    }
    with pytest.raises(KeyError):
        calculate_courier_efficiency({}, deliveries, "c1")


def test_deliveries_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        calculate_courier_efficiency({}, None, "c1")


def test_deliveries_list_raises_attribute_error():
    deliveries = [{"courier_id": "c1", "status": "delivered"}]
    with pytest.raises(AttributeError):
        calculate_courier_efficiency({}, deliveries, "c1")


def test_delivery_entry_not_dict_raises_attribute_error():
    deliveries = {"d1": "invalid_entry"}
    with pytest.raises(AttributeError):
        calculate_courier_efficiency({}, deliveries, "c1")
