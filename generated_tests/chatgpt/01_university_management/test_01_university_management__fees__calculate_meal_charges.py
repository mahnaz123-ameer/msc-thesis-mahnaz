from fees import calculate_meal_charges
import json
import pytest


def test_calculate_meal_charges_01_normal_example():
    result = calculate_meal_charges(days=30)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '4500'

def test_calculate_meal_charges_02_zero_days():
    result = calculate_meal_charges(days=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_meal_charges_03_one_days():
    result = calculate_meal_charges(days=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '150'

def test_calculate_meal_charges_04_days():
    result = calculate_meal_charges(days=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1500'

def test_calculate_meal_charges_05_days():
    result = calculate_meal_charges(days=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '15000'

def test_calculate_meal_charges_06_negative_days():
    result = calculate_meal_charges(days=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_meal_charges_07_lower_boundary_days():
    result = calculate_meal_charges(days=29)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '4350'

def test_calculate_meal_charges_08_upper_boundary_days():
    result = calculate_meal_charges(days=31)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '4650'

def test_calculate_meal_charges_09_empty_string_plan():
    result = calculate_meal_charges(days=30, plan='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_meal_charges_10_missing_value_plan():
    result = calculate_meal_charges(days=30, plan='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
