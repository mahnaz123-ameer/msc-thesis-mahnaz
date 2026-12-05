from billing import calculate_refund
import json
import pytest


def test_calculate_refund_01_normal_example():
    result = calculate_refund(advance_paid=10, services_rendered=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_02_zero_advance_paid():
    result = calculate_refund(advance_paid=0, services_rendered=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_03_one_advance_paid():
    result = calculate_refund(advance_paid=1, services_rendered=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_04_advance_paid():
    result = calculate_refund(advance_paid=100, services_rendered=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '90'

def test_calculate_refund_05_negative_advance_paid():
    result = calculate_refund(advance_paid=-1, services_rendered=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_refund_06_lower_boundary_advance_paid():
    result = calculate_refund(advance_paid=9, services_rendered=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_refund_07_upper_boundary_advance_paid():
    result = calculate_refund(advance_paid=11, services_rendered=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_calculate_refund_08_zero_services_rendered():
    result = calculate_refund(advance_paid=10, services_rendered=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_calculate_refund_09_one_services_rendered():
    result = calculate_refund(advance_paid=10, services_rendered=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '9'

def test_calculate_refund_10_services_rendered():
    result = calculate_refund(advance_paid=10, services_rendered=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'
