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



def test_calculate_total_inventory_value_invalid_input_type():
    with pytest.raises(TypeError):
        calculate_total_inventory_value(None)

def test_calculate_total_inventory_value_missing_keys():
    inventory = {
        "MedA": {"stock": 10}  # Missing "unit_price"
    }
    with pytest.raises(KeyError):
        calculate_total_inventory_value(inventory)
