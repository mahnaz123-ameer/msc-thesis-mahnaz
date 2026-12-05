from appointment import count_appointments_by_doctor
import json
import pytest


def test_count_appointments_by_doctor_01_normal_example():
    result = count_appointments_by_doctor(appointments={'APP001': {'doctor_id': 'DOC001'}}, doctor_id='DOC001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_count_appointments_by_doctor_02_empty_appointments():
    result = count_appointments_by_doctor(appointments={}, doctor_id='DOC001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_appointments_by_doctor_03_none_input_appointments():
    with pytest.raises(AttributeError):
        count_appointments_by_doctor(appointments=None, doctor_id='DOC001')

def test_count_appointments_by_doctor_04_unmatched_key_appointments():
    with pytest.raises(TypeError):
        count_appointments_by_doctor(appointments={'__edge__': 1}, doctor_id='DOC001')

def test_count_appointments_by_doctor_05_empty_string_doctor_id():
    result = count_appointments_by_doctor(appointments={'APP001': {'doctor_id': 'DOC001'}}, doctor_id='')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_appointments_by_doctor_06_missing_value_doctor_id():
    result = count_appointments_by_doctor(appointments={'APP001': {'doctor_id': 'DOC001'}}, doctor_id='__missing__')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_appointments_by_doctor_07_none_input_doctor_id():
    result = count_appointments_by_doctor(appointments={'APP001': {'doctor_id': 'DOC001'}}, doctor_id=None)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_appointments_by_doctor_08_alternate_value_doctor_id():
    result = count_appointments_by_doctor(appointments={'APP001': {'doctor_id': 'DOC001'}}, doctor_id='DOC001_edge')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_appointments_by_doctor_09_combined_boundary_inputs():
    result = count_appointments_by_doctor(appointments={}, doctor_id='__missing__')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_appointments_by_doctor_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        count_appointments_by_doctor(appointments=None, doctor_id='DOC001_edge')
