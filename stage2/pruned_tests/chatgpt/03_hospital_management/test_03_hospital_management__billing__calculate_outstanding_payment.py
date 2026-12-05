from billing import calculate_outstanding_payment
import json
import pytest


def test_calculate_outstanding_payment_01_normal_example():
    result = calculate_outstanding_payment(total_bill=10, advance_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_outstanding_payment_02_zero_total_bill():
    result = calculate_outstanding_payment(total_bill=0, advance_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_outstanding_payment_03_one_total_bill():
    result = calculate_outstanding_payment(total_bill=1, advance_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_outstanding_payment_04_total_bill():
    result = calculate_outstanding_payment(total_bill=100, advance_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '90'

def test_calculate_outstanding_payment_05_negative_total_bill():
    result = calculate_outstanding_payment(total_bill=-1, advance_paid=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_outstanding_payment_06_lower_boundary_total_bill():
    result = calculate_outstanding_payment(total_bill=9, advance_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_outstanding_payment_07_upper_boundary_total_bill():
    result = calculate_outstanding_payment(total_bill=11, advance_paid=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_calculate_outstanding_payment_08_zero_advance_paid():
    result = calculate_outstanding_payment(total_bill=10, advance_paid=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_calculate_outstanding_payment_09_one_advance_paid():
    result = calculate_outstanding_payment(total_bill=10, advance_paid=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '9'

def test_calculate_outstanding_payment_10_advance_paid():
    result = calculate_outstanding_payment(total_bill=10, advance_paid=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'
