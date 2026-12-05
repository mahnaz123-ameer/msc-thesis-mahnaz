from staff import calculate_overtime_pay
import json
import pytest


def test_calculate_overtime_pay_01_normal_example():
    result = calculate_overtime_pay(hourly_rate=5.5, overtime_hours=8)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '66.0'

def test_calculate_overtime_pay_02_zero_hourly_rate():
    result = calculate_overtime_pay(hourly_rate=0, overtime_hours=8)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_overtime_pay_03_one_hourly_rate():
    result = calculate_overtime_pay(hourly_rate=1, overtime_hours=8)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12.0'

def test_calculate_overtime_pay_04_hourly_rate():
    result = calculate_overtime_pay(hourly_rate=10, overtime_hours=8)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '120.0'

def test_calculate_overtime_pay_05_hourly_rate():
    result = calculate_overtime_pay(hourly_rate=100, overtime_hours=8)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1200.0'

def test_calculate_overtime_pay_06_negative_hourly_rate():
    result = calculate_overtime_pay(hourly_rate=-1, overtime_hours=8)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_overtime_pay_07_lower_boundary_hourly_rate():
    result = calculate_overtime_pay(hourly_rate=4.5, overtime_hours=8)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '54.0'

def test_calculate_overtime_pay_08_upper_boundary_hourly_rate():
    result = calculate_overtime_pay(hourly_rate=6.5, overtime_hours=8)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '78.0'

def test_calculate_overtime_pay_09_zero_overtime_hours():
    result = calculate_overtime_pay(hourly_rate=5.5, overtime_hours=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_overtime_pay_10_one_overtime_hours():
    result = calculate_overtime_pay(hourly_rate=5.5, overtime_hours=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '8.25'
