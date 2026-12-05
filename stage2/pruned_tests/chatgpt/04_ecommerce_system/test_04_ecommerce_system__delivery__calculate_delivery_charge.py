from delivery import calculate_delivery_charge
import json
import pytest


def test_calculate_delivery_charge_01_normal_example():
    result = calculate_delivery_charge(weight_kg=10, zone='sample')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '370'

def test_calculate_delivery_charge_02_zero_weight_kg():
    result = calculate_delivery_charge(weight_kg=0, zone='sample')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100'

def test_calculate_delivery_charge_03_one_weight_kg():
    result = calculate_delivery_charge(weight_kg=1, zone='sample')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100'

def test_calculate_delivery_charge_04_weight_kg():
    result = calculate_delivery_charge(weight_kg=100, zone='sample')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '3070'

def test_calculate_delivery_charge_05_negative_weight_kg():
    result = calculate_delivery_charge(weight_kg=-1, zone='sample')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_delivery_charge_06_lower_boundary_weight_kg():
    result = calculate_delivery_charge(weight_kg=9, zone='sample')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '340'

def test_calculate_delivery_charge_07_upper_boundary_weight_kg():
    result = calculate_delivery_charge(weight_kg=11, zone='sample')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '400'

def test_calculate_delivery_charge_08_empty_string_zone():
    result = calculate_delivery_charge(weight_kg=10, zone='')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '370'

def test_calculate_delivery_charge_09_missing_value_zone():
    result = calculate_delivery_charge(weight_kg=10, zone='__missing__')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '370'

def test_calculate_delivery_charge_10_none_input_zone():
    result = calculate_delivery_charge(weight_kg=10, zone=None)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '370'
