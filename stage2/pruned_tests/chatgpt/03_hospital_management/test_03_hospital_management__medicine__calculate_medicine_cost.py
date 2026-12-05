from medicine import calculate_medicine_cost
import json
import pytest


def test_calculate_medicine_cost_01_normal_example():
    result = calculate_medicine_cost(inventory={'MED001': {'unit_price': 250}}, med_id='MED001', quantity=2)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '500'

def test_calculate_medicine_cost_02_empty_inventory():
    result = calculate_medicine_cost(inventory={}, med_id='MED001', quantity=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_medicine_cost_03_none_input_inventory():
    with pytest.raises(TypeError):
        calculate_medicine_cost(inventory=None, med_id='MED001', quantity=2)

def test_calculate_medicine_cost_04_unmatched_key_inventory():
    result = calculate_medicine_cost(inventory={'__edge__': 1}, med_id='MED001', quantity=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_medicine_cost_05_empty_string_med_id():
    result = calculate_medicine_cost(inventory={'MED001': {'unit_price': 250}}, med_id='', quantity=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_medicine_cost_06_missing_value_med_id():
    result = calculate_medicine_cost(inventory={'MED001': {'unit_price': 250}}, med_id='__missing__', quantity=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_medicine_cost_07_none_input_med_id():
    result = calculate_medicine_cost(inventory={'MED001': {'unit_price': 250}}, med_id=None, quantity=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_medicine_cost_08_alternate_value_med_id():
    result = calculate_medicine_cost(inventory={'MED001': {'unit_price': 250}}, med_id='MED001_edge', quantity=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_medicine_cost_09_zero_quantity():
    result = calculate_medicine_cost(inventory={'MED001': {'unit_price': 250}}, med_id='MED001', quantity=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_medicine_cost_10_one_quantity():
    result = calculate_medicine_cost(inventory={'MED001': {'unit_price': 250}}, med_id='MED001', quantity=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '250'
