from fees import calculate_hostel_fee
import json
import pytest


def test_calculate_hostel_fee_01_normal_example():
    result = calculate_hostel_fee(months=12)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '96000'

def test_calculate_hostel_fee_02_zero_months():
    result = calculate_hostel_fee(months=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_hostel_fee_03_one_months():
    result = calculate_hostel_fee(months=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '8000'

def test_calculate_hostel_fee_04_months():
    result = calculate_hostel_fee(months=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '80000'

def test_calculate_hostel_fee_05_months():
    result = calculate_hostel_fee(months=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '800000'

def test_calculate_hostel_fee_06_negative_months():
    result = calculate_hostel_fee(months=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_hostel_fee_07_lower_boundary_months():
    result = calculate_hostel_fee(months=11)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '88000'

def test_calculate_hostel_fee_08_upper_boundary_months():
    result = calculate_hostel_fee(months=13)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '104000'

def test_calculate_hostel_fee_09_room_type():
    result = calculate_hostel_fee(months=12, room_type='standard')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_hostel_fee_10_empty_string_room_type():
    result = calculate_hostel_fee(months=12, room_type='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
