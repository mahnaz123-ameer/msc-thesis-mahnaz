from rider import calculate_cashback
import json
import pytest


def test_calculate_cashback_01_normal_example():
    result = calculate_cashback(fare=120, cashback_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12.0'

def test_calculate_cashback_02_zero_fare():
    result = calculate_cashback(fare=0, cashback_percent=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_cashback_03_one_fare():
    result = calculate_cashback(fare=1, cashback_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'

def test_calculate_cashback_04_fare():
    result = calculate_cashback(fare=10, cashback_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_cashback_05_fare():
    result = calculate_cashback(fare=100, cashback_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'

def test_calculate_cashback_06_negative_fare():
    result = calculate_cashback(fare=-1, cashback_percent=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_cashback_07_lower_boundary_fare():
    result = calculate_cashback(fare=119, cashback_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '11.9'

def test_calculate_cashback_08_upper_boundary_fare():
    result = calculate_cashback(fare=121, cashback_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12.1'

def test_calculate_cashback_09_zero_cashback_percent():
    result = calculate_cashback(fare=120, cashback_percent=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_cashback_10_one_cashback_percent():
    result = calculate_cashback(fare=120, cashback_percent=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.2'
