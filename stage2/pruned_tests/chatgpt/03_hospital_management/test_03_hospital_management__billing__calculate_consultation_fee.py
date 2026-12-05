from billing import calculate_consultation_fee
import json
import pytest


def test_calculate_consultation_fee_01_normal_example():
    result = calculate_consultation_fee(doctor_type='standard')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_consultation_fee_02_empty_string_doctor_type():
    result = calculate_consultation_fee(doctor_type='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_consultation_fee_03_missing_value_doctor_type():
    result = calculate_consultation_fee(doctor_type='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_consultation_fee_04_none_input_doctor_type():
    result = calculate_consultation_fee(doctor_type=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_consultation_fee_05_alternate_value_doctor_type():
    result = calculate_consultation_fee(doctor_type='standard_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_consultation_fee_06_zero_duration_mins():
    result = calculate_consultation_fee(doctor_type='standard', duration_mins=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_consultation_fee_07_one_duration_mins():
    result = calculate_consultation_fee(doctor_type='standard', duration_mins=1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_consultation_fee_08_duration_mins():
    result = calculate_consultation_fee(doctor_type='standard', duration_mins=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_consultation_fee_09_duration_mins():
    result = calculate_consultation_fee(doctor_type='standard', duration_mins=100)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_consultation_fee_10_negative_duration_mins():
    result = calculate_consultation_fee(doctor_type='standard', duration_mins=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
