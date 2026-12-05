from mobile_banking import calculate_send_money_fee
import json
import pytest


def test_calculate_send_money_fee_01_normal_example():
    result = calculate_send_money_fee(amount=10001)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '20'

def test_calculate_send_money_fee_02_amount():
    result = calculate_send_money_fee(amount=1000)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5'

def test_calculate_send_money_fee_03_zero_amount():
    result = calculate_send_money_fee(amount=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_send_money_fee_04_one_amount():
    result = calculate_send_money_fee(amount=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5'

def test_calculate_send_money_fee_05_amount():
    result = calculate_send_money_fee(amount=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5'

def test_calculate_send_money_fee_06_amount():
    result = calculate_send_money_fee(amount=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5'

def test_calculate_send_money_fee_07_negative_amount():
    result = calculate_send_money_fee(amount=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_send_money_fee_08_lower_boundary_amount():
    result = calculate_send_money_fee(amount=10000)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '15'

def test_calculate_send_money_fee_09_upper_boundary_amount():
    result = calculate_send_money_fee(amount=10002)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '20'

def test_calculate_send_money_fee_additional_10_boundary_value_amount():
    result = calculate_send_money_fee(amount=2)
    assert type(result).__name__ == 'int'
