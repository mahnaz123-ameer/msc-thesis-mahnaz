from payment import calculate_installment_amount
import json
import pytest


def test_calculate_installment_amount_01_normal_example():
    result = calculate_installment_amount(total=10, num_installments=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_installment_amount_02_zero_total():
    result = calculate_installment_amount(total=0, num_installments=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_installment_amount_03_one_total():
    result = calculate_installment_amount(total=1, num_installments=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'

def test_calculate_installment_amount_04_total():
    result = calculate_installment_amount(total=100, num_installments=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'

def test_calculate_installment_amount_05_negative_total():
    result = calculate_installment_amount(total=-1, num_installments=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_installment_amount_06_lower_boundary_total():
    result = calculate_installment_amount(total=9, num_installments=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.9'

def test_calculate_installment_amount_07_upper_boundary_total():
    result = calculate_installment_amount(total=11, num_installments=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.1'

def test_calculate_installment_amount_08_zero_num_installments():
    result = calculate_installment_amount(total=10, num_installments=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_installment_amount_09_one_num_installments():
    result = calculate_installment_amount(total=10, num_installments=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'

def test_calculate_installment_amount_10_num_installments():
    result = calculate_installment_amount(total=10, num_installments=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'
