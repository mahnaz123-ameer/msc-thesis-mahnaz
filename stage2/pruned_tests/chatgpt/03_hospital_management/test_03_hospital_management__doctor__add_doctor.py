from doctor import add_doctor
import json
import pytest


def test_add_doctor_01_normal_example():
    result = add_doctor(doctors={}, doctor_id='DOC001', name='Alice', specialization='sample', degree='sample', experience_years=2, consultation_fee=50)
    assert type(result).__name__ == 'tuple'

def test_add_doctor_02_none_input_doctors():
    with pytest.raises(TypeError):
        add_doctor(doctors=None, doctor_id='DOC001', name='Alice', specialization='sample', degree='sample', experience_years=2, consultation_fee=50)

def test_add_doctor_03_unmatched_key_doctors():
    result = add_doctor(doctors={'__edge__': 1}, doctor_id='DOC001', name='Alice', specialization='sample', degree='sample', experience_years=2, consultation_fee=50)
    assert type(result).__name__ == 'tuple'

def test_add_doctor_04_empty_string_doctor_id():
    result = add_doctor(doctors={}, doctor_id='', name='Alice', specialization='sample', degree='sample', experience_years=2, consultation_fee=50)
    assert type(result).__name__ == 'tuple'

def test_add_doctor_05_missing_value_doctor_id():
    result = add_doctor(doctors={}, doctor_id='__missing__', name='Alice', specialization='sample', degree='sample', experience_years=2, consultation_fee=50)
    assert type(result).__name__ == 'tuple'

def test_add_doctor_06_none_input_doctor_id():
    result = add_doctor(doctors={}, doctor_id=None, name='Alice', specialization='sample', degree='sample', experience_years=2, consultation_fee=50)
    assert type(result).__name__ == 'tuple'

def test_add_doctor_07_alternate_value_doctor_id():
    result = add_doctor(doctors={}, doctor_id='DOC001_edge', name='Alice', specialization='sample', degree='sample', experience_years=2, consultation_fee=50)
    assert type(result).__name__ == 'tuple'

def test_add_doctor_08_empty_string_name():
    result = add_doctor(doctors={}, doctor_id='DOC001', name='', specialization='sample', degree='sample', experience_years=2, consultation_fee=50)
    assert type(result).__name__ == 'tuple'

def test_add_doctor_09_missing_value_name():
    result = add_doctor(doctors={}, doctor_id='DOC001', name='__missing__', specialization='sample', degree='sample', experience_years=2, consultation_fee=50)
    assert type(result).__name__ == 'tuple'

def test_add_doctor_10_none_input_name():
    result = add_doctor(doctors={}, doctor_id='DOC001', name=None, specialization='sample', degree='sample', experience_years=2, consultation_fee=50)
    assert type(result).__name__ == 'tuple'
