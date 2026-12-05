from fees import calculate_refund
import json
import pytest


def test_calculate_refund_01_normal_example():
    result = calculate_refund(paid_amount=1000, completed_weeks=10, total_weeks=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_02_zero_paid_amount():
    result = calculate_refund(paid_amount=0, completed_weeks=10, total_weeks=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_03_one_paid_amount():
    result = calculate_refund(paid_amount=1, completed_weeks=10, total_weeks=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_04_paid_amount():
    result = calculate_refund(paid_amount=10, completed_weeks=10, total_weeks=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_05_paid_amount():
    result = calculate_refund(paid_amount=100, completed_weeks=10, total_weeks=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_06_negative_paid_amount():
    result = calculate_refund(paid_amount=-1, completed_weeks=10, total_weeks=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_refund_07_lower_boundary_paid_amount():
    result = calculate_refund(paid_amount=999, completed_weeks=10, total_weeks=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_08_upper_boundary_paid_amount():
    result = calculate_refund(paid_amount=1001, completed_weeks=10, total_weeks=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_09_zero_completed_weeks():
    result = calculate_refund(paid_amount=1000, completed_weeks=0, total_weeks=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '750.0'

def test_calculate_refund_10_one_completed_weeks():
    result = calculate_refund(paid_amount=1000, completed_weeks=1, total_weeks=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '750.0'
