from billing import apply_discount
import json
import pytest


def test_apply_discount_01_normal_example():
    result = apply_discount(bill=10, discount_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '9.0'

def test_apply_discount_02_zero_bill():
    result = apply_discount(bill=0, discount_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_apply_discount_03_one_bill():
    result = apply_discount(bill=1, discount_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.9'

def test_apply_discount_04_bill():
    result = apply_discount(bill=100, discount_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '90.0'

def test_apply_discount_05_negative_bill():
    result = apply_discount(bill=-1, discount_percent=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_apply_discount_06_lower_boundary_bill():
    result = apply_discount(bill=9, discount_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '8.1'

def test_apply_discount_07_upper_boundary_bill():
    result = apply_discount(bill=11, discount_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '9.9'

def test_apply_discount_08_zero_discount_percent():
    result = apply_discount(bill=10, discount_percent=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'

def test_apply_discount_09_one_discount_percent():
    result = apply_discount(bill=10, discount_percent=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '9.9'

def test_apply_discount_10_discount_percent():
    result = apply_discount(bill=10, discount_percent=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'
