from patient import get_admitted_patients
import json
import pytest


def test_get_admitted_patients_01_normal_example():
    result = get_admitted_patients(patients={'PAT001': {'admitted': True}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PAT001": {"admitted": true}}'

def test_get_admitted_patients_02_empty_patients():
    result = get_admitted_patients(patients={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_admitted_patients_03_none_input_patients():
    with pytest.raises(AttributeError):
        get_admitted_patients(patients=None)

def test_get_admitted_patients_04_unmatched_key_patients():
    with pytest.raises(TypeError):
        get_admitted_patients(patients={'__edge__': 1})

def test_get_admitted_patients_additional_05_alternate_mapping_patients():
    with pytest.raises(TypeError):
        get_admitted_patients(patients={'__case_0__': 0})

def test_get_admitted_patients_additional_06_alternate_mapping_patients():
    with pytest.raises(TypeError):
        get_admitted_patients(patients={'__case_1__': 1})

def test_get_admitted_patients_additional_07_alternate_mapping_patients():
    with pytest.raises(TypeError):
        get_admitted_patients(patients={'__case_2__': 2})

def test_get_admitted_patients_additional_08_alternate_mapping_patients():
    with pytest.raises(TypeError):
        get_admitted_patients(patients={'__case_3__': 3})

def test_get_admitted_patients_additional_09_alternate_mapping_patients():
    with pytest.raises(TypeError):
        get_admitted_patients(patients={'__case_4__': 4})

def test_get_admitted_patients_additional_10_alternate_mapping_patients():
    with pytest.raises(TypeError):
        get_admitted_patients(patients={'__case_5__': 5})
