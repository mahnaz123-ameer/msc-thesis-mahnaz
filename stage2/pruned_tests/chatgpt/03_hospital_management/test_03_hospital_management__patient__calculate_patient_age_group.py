from patient import calculate_patient_age_group
import json
import pytest


def test_calculate_patient_age_group_01_normal_example():
    result = calculate_patient_age_group(age=60)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Senior"'

def test_calculate_patient_age_group_02_age():
    result = calculate_patient_age_group(age=25)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Adult"'

def test_calculate_patient_age_group_03_zero_age():
    result = calculate_patient_age_group(age=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Infant"'

def test_calculate_patient_age_group_04_one_age():
    result = calculate_patient_age_group(age=1)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Infant"'

def test_calculate_patient_age_group_05_age():
    result = calculate_patient_age_group(age=10)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Child"'

def test_calculate_patient_age_group_06_age():
    result = calculate_patient_age_group(age=100)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Senior"'

def test_calculate_patient_age_group_07_negative_age():
    result = calculate_patient_age_group(age=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_patient_age_group_08_lower_boundary_age():
    result = calculate_patient_age_group(age=59)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Adult"'

def test_calculate_patient_age_group_09_upper_boundary_age():
    result = calculate_patient_age_group(age=61)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"Senior"'

def test_calculate_patient_age_group_additional_10_boundary_value_age():
    result = calculate_patient_age_group(age=2)
    assert type(result).__name__ == 'str'
