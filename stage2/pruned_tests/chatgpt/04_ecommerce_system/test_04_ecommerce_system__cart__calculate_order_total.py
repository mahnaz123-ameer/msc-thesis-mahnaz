from cart import calculate_order_total
import json
import pytest


def test_calculate_order_total_01_normal_example():
    result = calculate_order_total(subtotal=10, shipping=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '20'

def test_calculate_order_total_02_zero_subtotal():
    result = calculate_order_total(subtotal=0, shipping=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_calculate_order_total_03_one_subtotal():
    result = calculate_order_total(subtotal=1, shipping=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '11'

def test_calculate_order_total_04_subtotal():
    result = calculate_order_total(subtotal=100, shipping=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '110'

def test_calculate_order_total_05_negative_subtotal():
    result = calculate_order_total(subtotal=-1, shipping=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_order_total_06_lower_boundary_subtotal():
    result = calculate_order_total(subtotal=9, shipping=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '19'

def test_calculate_order_total_07_upper_boundary_subtotal():
    result = calculate_order_total(subtotal=11, shipping=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '21'

def test_calculate_order_total_08_zero_shipping():
    result = calculate_order_total(subtotal=10, shipping=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_calculate_order_total_09_one_shipping():
    result = calculate_order_total(subtotal=10, shipping=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '11'

def test_calculate_order_total_10_shipping():
    result = calculate_order_total(subtotal=10, shipping=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '110'
