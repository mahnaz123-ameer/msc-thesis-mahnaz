from medicine import dispense_medicine
import json
import pytest


def test_dispense_medicine_01_normal_example():
    result = dispense_medicine(inventory={'MED001': {'stock': 100}}, med_id='MED001', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_dispense_medicine_02_empty_inventory():
    result = dispense_medicine(inventory={}, med_id='MED001', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_dispense_medicine_03_none_input_inventory():
    with pytest.raises(TypeError):
        dispense_medicine(inventory=None, med_id='MED001', quantity=2)

def test_dispense_medicine_04_unmatched_key_inventory():
    result = dispense_medicine(inventory={'__edge__': 1}, med_id='MED001', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_dispense_medicine_05_empty_string_med_id():
    result = dispense_medicine(inventory={'MED001': {'stock': 100}}, med_id='', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_dispense_medicine_06_missing_value_med_id():
    result = dispense_medicine(inventory={'MED001': {'stock': 100}}, med_id='__missing__', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_dispense_medicine_07_none_input_med_id():
    result = dispense_medicine(inventory={'MED001': {'stock': 100}}, med_id=None, quantity=2)
    assert type(result).__name__ == 'tuple'

def test_dispense_medicine_08_alternate_value_med_id():
    result = dispense_medicine(inventory={'MED001': {'stock': 100}}, med_id='MED001_edge', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_dispense_medicine_09_zero_quantity():
    result = dispense_medicine(inventory={'MED001': {'stock': 100}}, med_id='MED001', quantity=0)
    assert type(result).__name__ == 'tuple'

def test_dispense_medicine_10_one_quantity():
    result = dispense_medicine(inventory={'MED001': {'stock': 100}}, med_id='MED001', quantity=1)
    assert type(result).__name__ == 'tuple'
