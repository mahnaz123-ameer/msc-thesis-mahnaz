from medicine import calculate_dosage
import json
import pytest



def test_calculate_dosage_02_zero_weight_kg():
    result = calculate_dosage(weight_kg=0, dose_per_kg=10, frequency_per_day=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_dosage_03_one_weight_kg():
    result = calculate_dosage(weight_kg=1, dose_per_kg=10, frequency_per_day=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'


def test_calculate_dosage_05_negative_weight_kg():
    result = calculate_dosage(weight_kg=-1, dose_per_kg=10, frequency_per_day=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_dosage_08_zero_dose_per_kg():
    result = calculate_dosage(weight_kg=10, dose_per_kg=0, frequency_per_day=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_dosage_09_one_dose_per_kg():
    result = calculate_dosage(weight_kg=10, dose_per_kg=1, frequency_per_day=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

