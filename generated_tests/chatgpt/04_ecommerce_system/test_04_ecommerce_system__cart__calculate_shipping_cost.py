from cart import calculate_shipping_cost
import json
import pytest


def test_calculate_shipping_cost_01_normal_example():
    result = calculate_shipping_cost(subtotal=10, weight_kg=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '160'

def test_calculate_shipping_cost_02_zero_subtotal():
    result = calculate_shipping_cost(subtotal=0, weight_kg=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '160'

def test_calculate_shipping_cost_03_one_subtotal():
    result = calculate_shipping_cost(subtotal=1, weight_kg=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '160'

def test_calculate_shipping_cost_04_subtotal():
    result = calculate_shipping_cost(subtotal=100, weight_kg=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '160'

def test_calculate_shipping_cost_05_negative_subtotal():
    result = calculate_shipping_cost(subtotal=-1, weight_kg=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '160'

def test_calculate_shipping_cost_06_lower_boundary_subtotal():
    result = calculate_shipping_cost(subtotal=9, weight_kg=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '160'

def test_calculate_shipping_cost_07_upper_boundary_subtotal():
    result = calculate_shipping_cost(subtotal=11, weight_kg=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '160'

def test_calculate_shipping_cost_08_zero_weight_kg():
    result = calculate_shipping_cost(subtotal=10, weight_kg=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '60'

def test_calculate_shipping_cost_09_one_weight_kg():
    result = calculate_shipping_cost(subtotal=10, weight_kg=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '60'

def test_calculate_shipping_cost_10_weight_kg():
    result = calculate_shipping_cost(subtotal=10, weight_kg=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1960'
