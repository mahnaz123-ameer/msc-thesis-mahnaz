from fees import get_outstanding_fee
import json
import pytest


def test_get_outstanding_fee_01_normal_example():
    result = get_outstanding_fee(total_fee=50, amount_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '40'

def test_get_outstanding_fee_02_zero_total_fee():
    result = get_outstanding_fee(total_fee=0, amount_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_outstanding_fee_03_one_total_fee():
    result = get_outstanding_fee(total_fee=1, amount_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_outstanding_fee_04_total_fee():
    result = get_outstanding_fee(total_fee=10, amount_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_outstanding_fee_05_total_fee():
    result = get_outstanding_fee(total_fee=100, amount_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '90'

def test_get_outstanding_fee_06_negative_total_fee():
    result = get_outstanding_fee(total_fee=-1, amount_paid=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_outstanding_fee_07_lower_boundary_total_fee():
    result = get_outstanding_fee(total_fee=49, amount_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '39'

def test_get_outstanding_fee_08_upper_boundary_total_fee():
    result = get_outstanding_fee(total_fee=51, amount_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '41'

def test_get_outstanding_fee_09_zero_amount_paid():
    result = get_outstanding_fee(total_fee=50, amount_paid=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '50'

def test_get_outstanding_fee_10_one_amount_paid():
    result = get_outstanding_fee(total_fee=50, amount_paid=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '49'
