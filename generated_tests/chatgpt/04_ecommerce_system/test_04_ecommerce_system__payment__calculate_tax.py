from payment import calculate_tax
import json
import pytest


def test_calculate_tax_01_normal_example():
    result = calculate_tax(subtotal=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.5'

def test_calculate_tax_02_zero_subtotal():
    result = calculate_tax(subtotal=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_tax_03_one_subtotal():
    result = calculate_tax(subtotal=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.05'

def test_calculate_tax_04_subtotal():
    result = calculate_tax(subtotal=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.0'

def test_calculate_tax_05_negative_subtotal():
    result = calculate_tax(subtotal=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_tax_06_lower_boundary_subtotal():
    result = calculate_tax(subtotal=9)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.45'

def test_calculate_tax_07_upper_boundary_subtotal():
    result = calculate_tax(subtotal=11)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.55'

def test_calculate_tax_08_tax_rate():
    result = calculate_tax(subtotal=10, tax_rate=5.5)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.55'

def test_calculate_tax_09_zero_tax_rate():
    result = calculate_tax(subtotal=10, tax_rate=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_tax_10_one_tax_rate():
    result = calculate_tax(subtotal=10, tax_rate=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'
