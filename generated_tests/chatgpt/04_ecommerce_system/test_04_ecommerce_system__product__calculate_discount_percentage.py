from product import calculate_discount_percentage
import json
import pytest


def test_calculate_discount_percentage_01_normal_example():
    result = calculate_discount_percentage(original_price=250, current_price=250)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_discount_percentage_02_zero_original_price():
    result = calculate_discount_percentage(original_price=0, current_price=250)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_discount_percentage_03_one_original_price():
    result = calculate_discount_percentage(original_price=1, current_price=250)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_discount_percentage_04_original_price():
    result = calculate_discount_percentage(original_price=10, current_price=250)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_discount_percentage_05_original_price():
    result = calculate_discount_percentage(original_price=100, current_price=250)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_discount_percentage_06_negative_original_price():
    result = calculate_discount_percentage(original_price=-1, current_price=250)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_discount_percentage_07_lower_boundary_original_price():
    result = calculate_discount_percentage(original_price=249, current_price=250)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_discount_percentage_08_upper_boundary_original_price():
    result = calculate_discount_percentage(original_price=251, current_price=250)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.4'

def test_calculate_discount_percentage_09_zero_current_price():
    result = calculate_discount_percentage(original_price=250, current_price=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100.0'

def test_calculate_discount_percentage_10_one_current_price():
    result = calculate_discount_percentage(original_price=250, current_price=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '99.6'
