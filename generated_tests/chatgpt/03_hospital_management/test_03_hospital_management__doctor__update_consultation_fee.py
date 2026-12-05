from doctor import update_consultation_fee
import json
import pytest


def test_update_consultation_fee_01_normal_example():
    result = update_consultation_fee(doctors={'DOC001': {'consultation_fee': 50}}, doctor_id='DOC001', new_fee=50)
    assert type(result).__name__ == 'tuple'

def test_update_consultation_fee_02_empty_doctors():
    result = update_consultation_fee(doctors={}, doctor_id='DOC001', new_fee=50)
    assert type(result).__name__ == 'tuple'

def test_update_consultation_fee_03_none_input_doctors():
    with pytest.raises(TypeError):
        update_consultation_fee(doctors=None, doctor_id='DOC001', new_fee=50)

def test_update_consultation_fee_04_unmatched_key_doctors():
    result = update_consultation_fee(doctors={'__edge__': 1}, doctor_id='DOC001', new_fee=50)
    assert type(result).__name__ == 'tuple'

def test_update_consultation_fee_05_empty_string_doctor_id():
    result = update_consultation_fee(doctors={'DOC001': {'consultation_fee': 50}}, doctor_id='', new_fee=50)
    assert type(result).__name__ == 'tuple'

def test_update_consultation_fee_06_missing_value_doctor_id():
    result = update_consultation_fee(doctors={'DOC001': {'consultation_fee': 50}}, doctor_id='__missing__', new_fee=50)
    assert type(result).__name__ == 'tuple'

def test_update_consultation_fee_07_none_input_doctor_id():
    result = update_consultation_fee(doctors={'DOC001': {'consultation_fee': 50}}, doctor_id=None, new_fee=50)
    assert type(result).__name__ == 'tuple'

def test_update_consultation_fee_08_alternate_value_doctor_id():
    result = update_consultation_fee(doctors={'DOC001': {'consultation_fee': 50}}, doctor_id='DOC001_edge', new_fee=50)
    assert type(result).__name__ == 'tuple'

def test_update_consultation_fee_09_zero_new_fee():
    result = update_consultation_fee(doctors={'DOC001': {'consultation_fee': 50}}, doctor_id='DOC001', new_fee=0)
    assert type(result).__name__ == 'tuple'

def test_update_consultation_fee_10_one_new_fee():
    result = update_consultation_fee(doctors={'DOC001': {'consultation_fee': 50}}, doctor_id='DOC001', new_fee=1)
    assert type(result).__name__ == 'tuple'
