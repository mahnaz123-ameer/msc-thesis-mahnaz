from appointment import get_doctor_appointments
import json
import pytest


def test_get_doctor_appointments_01_normal_example():
    result = get_doctor_appointments(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15'}}, doctor_id='DOC001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"APP001": {"doctor_id": "DOC001", "date": "2026-01-15"}}'

def test_get_doctor_appointments_02_empty_appointments():
    result = get_doctor_appointments(appointments={}, doctor_id='DOC001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_doctor_appointments_03_none_input_appointments():
    with pytest.raises(AttributeError):
        get_doctor_appointments(appointments=None, doctor_id='DOC001')

def test_get_doctor_appointments_04_unmatched_key_appointments():
    with pytest.raises(TypeError):
        get_doctor_appointments(appointments={'__edge__': 1}, doctor_id='DOC001')

def test_get_doctor_appointments_05_empty_string_doctor_id():
    result = get_doctor_appointments(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15'}}, doctor_id='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_doctor_appointments_06_missing_value_doctor_id():
    result = get_doctor_appointments(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15'}}, doctor_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_doctor_appointments_07_none_input_doctor_id():
    result = get_doctor_appointments(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15'}}, doctor_id=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_doctor_appointments_08_alternate_value_doctor_id():
    result = get_doctor_appointments(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15'}}, doctor_id='DOC001_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_doctor_appointments_09_default_date():
    result = get_doctor_appointments(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15'}}, doctor_id='DOC001', date=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"APP001": {"doctor_id": "DOC001", "date": "2026-01-15"}}'

def test_get_doctor_appointments_10_empty_string_date():
    result = get_doctor_appointments(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15'}}, doctor_id='DOC001', date='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"APP001": {"doctor_id": "DOC001", "date": "2026-01-15"}}'
