from payment import calculate_cashback
import json
import pytest


def test_calculate_cashback_01_normal_example():
    result = calculate_cashback(amount=1000, cashback_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100.0'

def test_calculate_cashback_02_zero_amount():
    result = calculate_cashback(amount=0, cashback_percent=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_cashback_03_one_amount():
    result = calculate_cashback(amount=1, cashback_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'



def test_calculate_cashback_06_negative_amount():
    result = calculate_cashback(amount=-1, cashback_percent=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'


def test_calculate_cashback_08_upper_boundary_amount():
    result = calculate_cashback(amount=1001, cashback_percent=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100'

def test_calculate_cashback_09_zero_cashback_percent():
    result = calculate_cashback(amount=1000, cashback_percent=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_cashback_10_one_cashback_percent():
    result = calculate_cashback(amount=1000, cashback_percent=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'
