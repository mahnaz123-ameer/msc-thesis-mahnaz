import pytest
from delivery import calculate_courier_efficiency


def _deliveries():
    return {
        "D1": {"courier_id": "C1", "status": "delivered"},
        "D2": {"courier_id": "C1", "status": "failed"},
        "D3": {"courier_id": "C1", "status": "delivered"},
        "D4": {"courier_id": "C2", "status": "in_transit"},
        "D5": {"status": "delivered"},
    }


def test_partial_success():
    assert calculate_courier_efficiency({}, _deliveries(), "C1") == 66.67


def test_zero_success():
    assert calculate_courier_efficiency({}, _deliveries(), "C2") == 0.0


def test_full_success():
    deliveries = {"D1": {"courier_id": "C1", "status": "delivered"}}
    assert calculate_courier_efficiency({}, deliveries, "C1") == 100.0


def test_no_deliveries_for_courier():
    assert calculate_courier_efficiency({}, _deliveries(), "C9") == 0.0


def test_empty_deliveries():
    result = calculate_courier_efficiency({}, {}, "C1")
    assert result == 0.0
    assert isinstance(result, float)


def test_couriers_arg_unused():
    assert calculate_courier_efficiency(None, _deliveries(), "C1") == 66.67


def test_status_case_sensitive():
    deliveries = {"D1": {"courier_id": "C1", "status": "Delivered"}}
    assert calculate_courier_efficiency({}, deliveries, "C1") == 0.0


def test_none_courier_id_matches_missing():
    assert calculate_courier_efficiency({}, _deliveries(), None) == 100.0


def test_half():
    deliveries = {
        "D1": {"courier_id": "C1", "status": "delivered"},
        "D2": {"courier_id": "C1", "status": "returned"},
    }
    assert calculate_courier_efficiency({}, deliveries, "C1") == 50.0


def test_rounding_one_third():
    deliveries = {
        "D1": {"courier_id": "C1", "status": "delivered"},
        "D2": {"courier_id": "C1", "status": "failed"},
        "D3": {"courier_id": "C1", "status": "failed"},
    }
    assert calculate_courier_efficiency({}, deliveries, "C1") == 33.33


def test_missing_status_raises():
    with pytest.raises(KeyError):
        calculate_courier_efficiency({}, {"D1": {"courier_id": "C1"}}, "C1")


def test_none_deliveries_raises():
    with pytest.raises(AttributeError):
        calculate_courier_efficiency({}, None, "C1")
