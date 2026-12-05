from medicine import is_safe_for_allergy
import json
import pytest


def test_is_safe_for_allergy_01_normal_example():
    result = is_safe_for_allergy(medicine_name='Alice', patient_allergies=['sample'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_safe_for_allergy_02_empty_string_medicine_name():
    result = is_safe_for_allergy(medicine_name='', patient_allergies=['sample'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_safe_for_allergy_03_missing_value_medicine_name():
    result = is_safe_for_allergy(medicine_name='__missing__', patient_allergies=['sample'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_safe_for_allergy_04_none_input_medicine_name():
    with pytest.raises(AttributeError):
        is_safe_for_allergy(medicine_name=None, patient_allergies=['sample'])

def test_is_safe_for_allergy_05_alternate_value_medicine_name():
    result = is_safe_for_allergy(medicine_name='Alice_edge', patient_allergies=['sample'])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_safe_for_allergy_06_empty_patient_allergies():
    result = is_safe_for_allergy(medicine_name='Alice', patient_allergies=[])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_safe_for_allergy_07_none_input_patient_allergies():
    result = is_safe_for_allergy(medicine_name='Alice', patient_allergies=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_safe_for_allergy_08_single_element_patient_allergies():
    with pytest.raises(AttributeError):
        is_safe_for_allergy(medicine_name='Alice', patient_allergies=[1])

def test_is_safe_for_allergy_09_duplicate_elements_patient_allergies():
    with pytest.raises(AttributeError):
        is_safe_for_allergy(medicine_name='Alice', patient_allergies=[1, 1])

def test_is_safe_for_allergy_10_combined_boundary_inputs():
    result = is_safe_for_allergy(medicine_name='', patient_allergies=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'
