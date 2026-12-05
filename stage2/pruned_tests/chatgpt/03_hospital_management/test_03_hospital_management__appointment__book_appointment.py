from appointment import book_appointment
import json
import pytest


def test_book_appointment_01_normal_example():
    result = book_appointment(appointments={'APP002': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='APP001', patient_id='PAT001', doctor_id='DOC001', date='2026-01-15', time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_book_appointment_02_empty_appointments():
    result = book_appointment(appointments={}, appt_id='APP001', patient_id='PAT001', doctor_id='DOC001', date='2026-01-15', time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_book_appointment_03_none_input_appointments():
    with pytest.raises(TypeError):
        book_appointment(appointments=None, appt_id='APP001', patient_id='PAT001', doctor_id='DOC001', date='2026-01-15', time_slot='10:00')

def test_book_appointment_04_unmatched_key_appointments():
    with pytest.raises(TypeError):
        book_appointment(appointments={'__edge__': 1}, appt_id='APP001', patient_id='PAT001', doctor_id='DOC001', date='2026-01-15', time_slot='10:00')

def test_book_appointment_05_empty_string_appt_id():
    result = book_appointment(appointments={'APP002': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='', patient_id='PAT001', doctor_id='DOC001', date='2026-01-15', time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_book_appointment_06_missing_value_appt_id():
    result = book_appointment(appointments={'APP002': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='__missing__', patient_id='PAT001', doctor_id='DOC001', date='2026-01-15', time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_book_appointment_07_none_input_appt_id():
    result = book_appointment(appointments={'APP002': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id=None, patient_id='PAT001', doctor_id='DOC001', date='2026-01-15', time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_book_appointment_08_alternate_value_appt_id():
    result = book_appointment(appointments={'APP002': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='APP001_edge', patient_id='PAT001', doctor_id='DOC001', date='2026-01-15', time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_book_appointment_09_empty_string_patient_id():
    result = book_appointment(appointments={'APP002': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='APP001', patient_id='', doctor_id='DOC001', date='2026-01-15', time_slot='10:00')
    assert type(result).__name__ == 'tuple'

def test_book_appointment_10_missing_value_patient_id():
    result = book_appointment(appointments={'APP002': {'doctor_id': 'DOC001', 'date': '2026-01-15', 'time_slot': '10:00', 'status': 'active'}}, appt_id='APP001', patient_id='__missing__', doctor_id='DOC001', date='2026-01-15', time_slot='10:00')
    assert type(result).__name__ == 'tuple'
