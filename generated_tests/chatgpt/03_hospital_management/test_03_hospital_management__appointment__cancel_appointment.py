from appointment import cancel_appointment
import json
import pytest


def test_cancel_appointment_01_normal_example():
    result = cancel_appointment(appointments={'APP001': {'status': 'active', 'cancel_reason': 'sample'}}, appt_id='APP001')
    assert type(result).__name__ == 'tuple'

def test_cancel_appointment_02_empty_appointments():
    result = cancel_appointment(appointments={}, appt_id='APP001')
    assert type(result).__name__ == 'tuple'

def test_cancel_appointment_03_none_input_appointments():
    with pytest.raises(TypeError):
        cancel_appointment(appointments=None, appt_id='APP001')

def test_cancel_appointment_04_unmatched_key_appointments():
    result = cancel_appointment(appointments={'__edge__': 1}, appt_id='APP001')
    assert type(result).__name__ == 'tuple'

def test_cancel_appointment_05_empty_string_appt_id():
    result = cancel_appointment(appointments={'APP001': {'status': 'active', 'cancel_reason': 'sample'}}, appt_id='')
    assert type(result).__name__ == 'tuple'

def test_cancel_appointment_06_missing_value_appt_id():
    result = cancel_appointment(appointments={'APP001': {'status': 'active', 'cancel_reason': 'sample'}}, appt_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_cancel_appointment_07_none_input_appt_id():
    result = cancel_appointment(appointments={'APP001': {'status': 'active', 'cancel_reason': 'sample'}}, appt_id=None)
    assert type(result).__name__ == 'tuple'

def test_cancel_appointment_08_alternate_value_appt_id():
    result = cancel_appointment(appointments={'APP001': {'status': 'active', 'cancel_reason': 'sample'}}, appt_id='APP001_edge')
    assert type(result).__name__ == 'tuple'

def test_cancel_appointment_09_reason():
    result = cancel_appointment(appointments={'APP001': {'status': 'active', 'cancel_reason': 'sample'}}, appt_id='APP001', reason='Requested by user')
    assert type(result).__name__ == 'tuple'

def test_cancel_appointment_10_missing_value_reason():
    result = cancel_appointment(appointments={'APP001': {'status': 'active', 'cancel_reason': 'sample'}}, appt_id='APP001', reason='__missing__')
    assert type(result).__name__ == 'tuple'
