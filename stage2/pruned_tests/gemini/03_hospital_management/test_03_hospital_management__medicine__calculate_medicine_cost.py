import pytest
from medicine import calculate_medicine_cost


def test_calculate_medicine_cost_normal():
    inventory = {"MED1": {"unit_price": 4.5, "stock": 20}}
    assert calculate_medicine_cost(inventory, "MED1", 3) == 13.5


def test_calculate_medicine_cost_rounding():
    inventory = {"MED1": {"unit_price": 1.234, "stock": 10}}
    assert calculate_medicine_cost(inventory, "MED1", 3) == 3.7


def test_calculate_medicine_cost_single_unit():
    inventory = {"MED1": {"unit_price": 9.999, "stock": 5}}
    assert calculate_medicine_cost(inventory, "MED1", 1) == 10.0


def test_calculate_medicine_cost_missing_medicine():
    inventory = {"MED1": {"unit_price": 4.5, "stock": 20}}
    assert calculate_medicine_cost(inventory, "MED2", 2) is None


def test_calculate_medicine_cost_empty_inventory():
    assert calculate_medicine_cost({}, "MED1", 1) is None


@pytest.mark.parametrize("qty", [0, -1, -5])
def test_calculate_medicine_cost_non_positive_quantity(qty):
    inventory = {"MED1": {"unit_price": 4.5, "stock": 20}}
    assert calculate_medicine_cost(inventory, "MED1", qty) is None
