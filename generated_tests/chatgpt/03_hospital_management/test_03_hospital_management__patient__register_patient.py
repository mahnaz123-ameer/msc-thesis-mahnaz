from patient import register_patient
import json
import pytest


def test_register_patient_01_normal_example():
    result = register_patient(patients={}, patient_id='PAT001', name='Alice', age=25, gender='Male', blood_group='A+', phone='01700000000')
    assert type(result).__name__ == 'tuple'

def test_register_patient_02_none_input_patients():
    with pytest.raises(TypeError):
        register_patient(patients=None, patient_id='PAT001', name='Alice', age=25, gender='Male', blood_group='A+', phone='01700000000')

def test_register_patient_03_unmatched_key_patients():
    result = register_patient(patients={'__edge__': 1}, patient_id='PAT001', name='Alice', age=25, gender='Male', blood_group='A+', phone='01700000000')
    assert type(result).__name__ == 'tuple'

def test_register_patient_04_empty_string_patient_id():
    result = register_patient(patients={}, patient_id='', name='Alice', age=25, gender='Male', blood_group='A+', phone='01700000000')
    assert type(result).__name__ == 'tuple'

def test_register_patient_05_missing_value_patient_id():
    result = register_patient(patients={}, patient_id='__missing__', name='Alice', age=25, gender='Male', blood_group='A+', phone='01700000000')
    assert type(result).__name__ == 'tuple'

def test_register_patient_06_none_input_patient_id():
    result = register_patient(patients={}, patient_id=None, name='Alice', age=25, gender='Male', blood_group='A+', phone='01700000000')
    assert type(result).__name__ == 'tuple'

def test_register_patient_07_alternate_value_patient_id():
    result = register_patient(patients={}, patient_id='PAT001_edge', name='Alice', age=25, gender='Male', blood_group='A+', phone='01700000000')
    assert type(result).__name__ == 'tuple'

def test_register_patient_08_empty_string_name():
    result = register_patient(patients={}, patient_id='PAT001', name='', age=25, gender='Male', blood_group='A+', phone='01700000000')
    assert type(result).__name__ == 'tuple'

def test_register_patient_09_missing_value_name():
    result = register_patient(patients={}, patient_id='PAT001', name='__missing__', age=25, gender='Male', blood_group='A+', phone='01700000000')
    assert type(result).__name__ == 'tuple'

def test_register_patient_10_none_input_name():
    result = register_patient(patients={}, patient_id='PAT001', name=None, age=25, gender='Male', blood_group='A+', phone='01700000000')
    assert type(result).__name__ == 'tuple'
