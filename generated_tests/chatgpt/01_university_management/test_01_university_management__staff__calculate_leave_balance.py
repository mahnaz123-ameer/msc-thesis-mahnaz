from staff import calculate_leave_balance
import json
import pytest


def test_calculate_leave_balance_01_normal_example():
    result = calculate_leave_balance(total_leave_days=30, used_leave_days=30)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_leave_balance_02_zero_total_leave_days():
    result = calculate_leave_balance(total_leave_days=0, used_leave_days=30)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_leave_balance_03_one_total_leave_days():
    result = calculate_leave_balance(total_leave_days=1, used_leave_days=30)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_leave_balance_04_total_leave_days():
    result = calculate_leave_balance(total_leave_days=10, used_leave_days=30)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_leave_balance_05_total_leave_days():
    result = calculate_leave_balance(total_leave_days=100, used_leave_days=30)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '70'

def test_calculate_leave_balance_06_negative_total_leave_days():
    result = calculate_leave_balance(total_leave_days=-1, used_leave_days=30)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_leave_balance_07_lower_boundary_total_leave_days():
    result = calculate_leave_balance(total_leave_days=29, used_leave_days=30)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_leave_balance_08_upper_boundary_total_leave_days():
    result = calculate_leave_balance(total_leave_days=31, used_leave_days=30)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_calculate_leave_balance_09_zero_used_leave_days():
    result = calculate_leave_balance(total_leave_days=30, used_leave_days=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '30'

def test_calculate_leave_balance_10_one_used_leave_days():
    result = calculate_leave_balance(total_leave_days=30, used_leave_days=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '29'
