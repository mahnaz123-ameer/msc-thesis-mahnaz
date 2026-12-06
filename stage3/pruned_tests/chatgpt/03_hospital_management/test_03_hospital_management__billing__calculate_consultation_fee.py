from billing import calculate_consultation_fee
import json
import pytest


def test_calculate_consultation_fee_01_normal_example():
    result = calculate_consultation_fee(doctor_type='standard')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_consultation_fee_04_none_input_doctor_type():
    result = calculate_consultation_fee(doctor_type=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'


def test_calculate_consultation_fee_06_zero_duration_mins():
    result = calculate_consultation_fee(doctor_type='standard', duration_mins=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'




def test_calculate_consultation_fee_10_negative_duration_mins():
    result = calculate_consultation_fee(doctor_type='standard', duration_mins=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
