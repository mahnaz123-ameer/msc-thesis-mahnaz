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



def test_calculate_overtime_pay_06_negative_hourly_rate():
    result = calculate_overtime_pay(hourly_rate=-1, overtime_hours=8)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_overtime_pay_09_zero_overtime_hours():
    result = calculate_overtime_pay(hourly_rate=5.5, overtime_hours=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_overtime_pay_10_one_overtime_hours():
    result = calculate_overtime_pay(hourly_rate=5.5, overtime_hours=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '8.25'
