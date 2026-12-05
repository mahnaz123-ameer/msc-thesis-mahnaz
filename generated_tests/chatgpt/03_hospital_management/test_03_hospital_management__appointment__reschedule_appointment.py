from appointment import reschedule_appointment
import json
import pytest


def test_reschedule_appointment_01_normal_example():
    result = reschedule_appointment(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='APP001', new_date='2026-01-15', new_time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_reschedule_appointment_02_empty_appointments():
    result = reschedule_appointment(appointments={}, appt_id='APP001', new_date='2026-01-15', new_time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_reschedule_appointment_03_none_input_appointments():
    with pytest.raises(TypeError):
        reschedule_appointment(appointments=None, appt_id='APP001', new_date='2026-01-15', new_time_slot='10:00')

def test_reschedule_appointment_04_unmatched_key_appointments():
    result = reschedule_appointment(appointments={'__edge__': 1}, appt_id='APP001', new_date='2026-01-15', new_time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_reschedule_appointment_05_empty_string_appt_id():
    result = reschedule_appointment(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='', new_date='2026-01-15', new_time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_reschedule_appointment_06_missing_value_appt_id():
    result = reschedule_appointment(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='__missing__', new_date='2026-01-15', new_time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_reschedule_appointment_07_none_input_appt_id():
    result = reschedule_appointment(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id=None, new_date='2026-01-15', new_time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_reschedule_appointment_08_alternate_value_appt_id():
    result = reschedule_appointment(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='APP001_edge', new_date='2026-01-15', new_time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_reschedule_appointment_09_empty_string_new_date():
    result = reschedule_appointment(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='APP001', new_date='', new_time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_reschedule_appointment_10_missing_value_new_date():
    result = reschedule_appointment(appointments={'APP001': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='APP001', new_date='__missing__', new_time_slot='10:00')
    assert type(result).__name__ == 'tuple'
