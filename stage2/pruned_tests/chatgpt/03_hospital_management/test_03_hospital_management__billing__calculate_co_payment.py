from billing import calculate_co_payment
import json
import pytest


def test_calculate_co_payment_01_normal_example():
    result = calculate_co_payment(bill=10, co_pay_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_co_payment_02_zero_bill():
    result = calculate_co_payment(bill=0, co_pay_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_co_payment_03_one_bill():
    result = calculate_co_payment(bill=1, co_pay_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'

def test_calculate_co_payment_04_bill():
    result = calculate_co_payment(bill=100, co_pay_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'

def test_calculate_co_payment_05_negative_bill():
    result = calculate_co_payment(bill=-1, co_pay_percent=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_co_payment_06_lower_boundary_bill():
    result = calculate_co_payment(bill=9, co_pay_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.9'

def test_calculate_co_payment_07_upper_boundary_bill():
    result = calculate_co_payment(bill=11, co_pay_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.1'

def test_calculate_co_payment_08_zero_co_pay_percent():
    result = calculate_co_payment(bill=10, co_pay_percent=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_co_payment_09_one_co_pay_percent():
    result = calculate_co_payment(bill=10, co_pay_percent=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'

def test_calculate_co_payment_10_co_pay_percent():
    result = calculate_co_payment(bill=10, co_pay_percent=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'
