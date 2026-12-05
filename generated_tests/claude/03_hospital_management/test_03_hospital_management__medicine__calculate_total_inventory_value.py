import pytest
from medicine import calculate_total_inventory_value


def test_single_item_value():
    inventory = {"M1": {"name": "Paracetamol", "stock": 100, "unit_price": 2.5}}
    assert calculate_total_inventory_value(inventory) == 250.0


def test_multiple_items_value():
    inventory = {
        "M1": {"name": "Paracetamol", "stock": 100, "unit_price": 2.5},
        "M2": {"name": "Amoxicillin", "stock": 50, "unit_price": 10},
        "M3": {"name": "Insulin", "stock": 10, "unit_price": 120.75},
    }
    assert calculate_total_inventory_value(inventory) == 1957.5


def test_empty_inventory_returns_zero():
    assert calculate_total_inventory_value({}) == 0


def test_zero_stock_item_contributes_nothing():
    inventory = {
        "M1": {"stock": 0, "unit_price": 99.99},
        "M2": {"stock": 3, "unit_price": 10},
    }
    assert calculate_total_inventory_value(inventory) == 30


def test_zero_price_item_contributes_nothing():
    inventory = {"M1": {"stock": 500, "unit_price": 0}}
    assert calculate_total_inventory_value(inventory) == 0


def test_result_rounded_to_two_decimals():
    inventory = {"M1": {"stock": 3, "unit_price": 0.333}}
    assert calculate_total_inventory_value(inventory) == 1.0


def test_float_precision_is_rounded():
    inventory = {
        "M1": {"stock": 1, "unit_price": 0.1},
        "M2": {"stock": 1, "unit_price": 0.2},
    }
    assert calculate_total_inventory_value(inventory) == 0.3


def test_large_values():
    inventory = {"M1": {"stock": 1_000_000, "unit_price": 1234.56}}
    assert calculate_total_inventory_value(inventory) == 1_234_560_000.0


def test_negative_stock_not_validated():
    inventory = {"M1": {"stock": -2, "unit_price": 10}}
    assert calculate_total_inventory_value(inventory) == -20


def test_does_not_modify_inventory():
    inventory = {"M1": {"stock": 5, "unit_price": 2}}
    calculate_total_inventory_value(inventory)
    assert inventory == {"M1": {"stock": 5, "unit_price": 2}}


def test_missing_stock_key_raises_key_error():
    with pytest.raises(KeyError):
        calculate_total_inventory_value({"M1": {"unit_price": 5}})


def test_missing_unit_price_key_raises_key_error():
    with pytest.raises(KeyError):
        calculate_total_inventory_value({"M1": {"stock": 5}})


def test_none_inventory_raises_attribute_error():
    with pytest.raises(AttributeError):
        calculate_total_inventory_value(None)


def test_none_price_raises_type_error():
    with pytest.raises(TypeError):
        calculate_total_inventory_value({"M1": {"stock": 5, "unit_price": None}})
