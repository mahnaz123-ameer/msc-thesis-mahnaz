import pytest
from delivery import calculate_total_delivery_cost


def test_total_cost_multiple_deliveries():
    deliveries = {"o1": {"charge": 60}, "o2": {"charge": 120.5}}
    assert calculate_total_delivery_cost(deliveries) == 180.5


def test_total_cost_single_delivery():
    assert calculate_total_delivery_cost({"o1": {"charge": 99.99}}) == 99.99


def test_total_cost_missing_charge_counts_as_zero():
    deliveries = {"o1": {"charge": 50}, "o2": {"zone": "dhaka"}}
    assert calculate_total_delivery_cost(deliveries) == 50


def test_total_cost_empty_deliveries():
    assert calculate_total_delivery_cost({}) == 0


def test_total_cost_all_missing_charges():
    assert calculate_total_delivery_cost({"o1": {}, "o2": {}}) == 0


def test_total_cost_rounds_float_sum():
    deliveries = {"o1": {"charge": 0.1}, "o2": {"charge": 0.2}}
    assert calculate_total_delivery_cost(deliveries) == 0.3


def test_total_cost_zero_charges():
    assert calculate_total_delivery_cost({"o1": {"charge": 0}, "o2": {"charge": 0}}) == 0


def test_total_cost_does_not_modify_input():
    deliveries = {"o1": {"charge": 10}}
    calculate_total_delivery_cost(deliveries)
    assert deliveries == {"o1": {"charge": 10}}


def test_total_cost_none_raises():
    with pytest.raises(AttributeError):
        calculate_total_delivery_cost(None)


def test_total_cost_list_input_raises():
    with pytest.raises(AttributeError):
        calculate_total_delivery_cost([{"charge": 10}])


def test_total_cost_string_charge_raises():
    with pytest.raises(TypeError):
        calculate_total_delivery_cost({"o1": {"charge": "10"}})
