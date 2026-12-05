from fare import calculate_driver_commission
import json
import pytest


def test_calculate_driver_commission_01_normal_example():
    result = calculate_driver_commission(fare=120)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '96.0'

def test_calculate_driver_commission_02_zero_fare():
    result = calculate_driver_commission(fare=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_driver_commission_03_one_fare():
    result = calculate_driver_commission(fare=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.8'

def test_calculate_driver_commission_04_fare():
    result = calculate_driver_commission(fare=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '8.0'

def test_calculate_driver_commission_05_fare():
    result = calculate_driver_commission(fare=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '80.0'

def test_calculate_driver_commission_06_negative_fare():
    result = calculate_driver_commission(fare=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_driver_commission_07_lower_boundary_fare():
    result = calculate_driver_commission(fare=119)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '95.2'

def test_calculate_driver_commission_08_upper_boundary_fare():
    result = calculate_driver_commission(fare=121)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '96.8'

def test_calculate_driver_commission_09_commission_percent():
    result = calculate_driver_commission(fare=120, commission_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12.0'

def test_calculate_driver_commission_10_zero_commission_percent():
    result = calculate_driver_commission(fare=120, commission_percent=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
