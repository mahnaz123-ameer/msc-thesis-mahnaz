import pytest
from inventory import calculate_total_inventory_value


# Mocking or defining get_total_stock if it's expected to be in the same module namespace
# Since the prompt only provides calculate_total_inventory_value, we need to ensure
# get_total_stock is available in the inventory module context, or we rely on it being there.
# Assuming standard import works, but if get_total_stock is internal, we define tests based on expected behavior.


def test_normal_inventory_value():
    inventory = {"p1": {"warehouse_a": 10}, "p2": {"warehouse_a": 5, "warehouse_b": 5}}
    costs = {"p1": 10.5, "p2": 2.0}

    # p1: 10 * 10.5 = 105.0
    # p2: (5 + 5) * 2.0 = 20.0
    # Total = 125.0
    assert calculate_total_inventory_value(inventory, costs) == 125.0


def test_missing_cost_defaults_to_zero():
    inventory = {"p1": {"warehouse_a": 10}, "p2": {"warehouse_a": 5}}
    costs = {"p1": 10.0}  # p2 cost is missing

    # p1: 10 * 10.0 = 100.0
    # p2: 5 * 0 = 0.0
    # Total = 100.0
    assert calculate_total_inventory_value(inventory, costs) == 100.0


def test_empty_inventory():
    inventory = {}
    costs = {"p1": 10.0}

    assert calculate_total_inventory_value(inventory, costs) == 0.0


def test_empty_costs():
    inventory = {"p1": {"warehouse_a": 10}}
    costs = {}

    assert calculate_total_inventory_value(inventory, costs) == 0.0


def test_zero_stock():
    inventory = {"p1": {"warehouse_a": 0}}
    costs = {"p1": 50.0}

    assert calculate_total_inventory_value(inventory, costs) == 0.0


def test_floating_point_precision():
    inventory = {"p1": {"warehouse_a": 3}}
    costs = {"p1": 0.1}

    # 3 * 0.1 = 0.30000000000000004 -> round to 2 decimal places -> 0.3
    assert calculate_total_inventory_value(inventory, costs) == 0.3
