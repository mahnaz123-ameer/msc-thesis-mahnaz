import pytest
from delivery import calculate_total_delivery_cost


def test_normal_case():
    deliveries = {
        "order1": {"charge": 10.5},
        "order2": {"charge": 15.25},
        "order3": {"charge": 4.25},
    }
    result = calculate_total_delivery_cost(deliveries)
    assert result == 30.0


def test_empty_deliveries():
    deliveries = {}
    result = calculate_total_delivery_cost(deliveries)
    assert result == 0.0


def test_missing_charge_key():
    deliveries = {
        "order1": {"charge": 10.0},
        "order2": {"weight": 5},  # Missing "charge" key
        "order3": {"charge": 5.0},
    }
    result = calculate_total_delivery_cost(deliveries)
    assert result == 15.0


def test_floating_point_precision():
    deliveries = {
        "order1": {"charge": 0.1},
        "order2": {"charge": 0.2},
    }
    result = calculate_total_delivery_cost(deliveries)
    assert result == 0.3


def test_zero_and_negative_charges():
    deliveries = {
        "order1": {"charge": 0.0},
        "order2": {"charge": -5.5},
        "order3": {"charge": 10.5},
    }
    result = calculate_total_delivery_cost(deliveries)
    assert result == 5.0


def test_invalid_input_type_not_a_dict():
    with pytest.raises(AttributeError):
        calculate_total_delivery_cost(None)

    with pytest.raises(AttributeError):
        calculate_total_delivery_cost([{"charge": 10.0}])
