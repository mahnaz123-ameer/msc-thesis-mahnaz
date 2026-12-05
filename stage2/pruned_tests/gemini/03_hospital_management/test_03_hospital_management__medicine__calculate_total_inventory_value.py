from medicine import calculate_total_inventory_value
import pytest

def test_calculate_total_inventory_value_normal():
    inventory = {
        "Paracetamol": {"stock": 100, "unit_price": 0.50},
        "Ibuprofen": {"stock": 200, "unit_price": 0.75}
    }
    # (100 * 0.50) + (200 * 0.75) = 50 + 150 = 200.0
    assert calculate_total_inventory_value(inventory) == 200.0

def test_calculate_total_inventory_value_empty():
    inventory = {}
    assert calculate_total_inventory_value(inventory) == 0.0

def test_calculate_total_inventory_value_floating_point_precision():
    inventory = {
        "MedA": {"stock": 3, "unit_price": 0.1},
        "MedB": {"stock": 3, "unit_price": 0.2}
    }
    # (3 * 0.1) + (3 * 0.2) = 0.3 + 0.6 = 0.8999999999999999 -> rounded to 0.9
    assert calculate_total_inventory_value(inventory) == 0.9

def test_calculate_total_inventory_value_zero_stock_or_price():
    inventory = {
        "MedA": {"stock": 0, "unit_price": 10.0},
        "MedB": {"stock": 50, "unit_price": 0.0}
    }
    assert calculate_total_inventory_value(inventory) == 0.0

def test_calculate_total_inventory_value_invalid_input_type():
    with pytest.raises(TypeError):
        calculate_total_inventory_value(None)

def test_calculate_total_inventory_value_missing_keys():
    inventory = {
        "MedA": {"stock": 10}  # Missing "unit_price"
    }
    with pytest.raises(KeyError):
        calculate_total_inventory_value(inventory)
