from doctor import get_average_rating
import json
import pytest


def test_get_average_rating_01_normal_example():
    result = get_average_rating(doctors={'DOC001': {'rating': [10, 20, 10]}}, doctor_id='DOC001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '13.33'

def test_get_average_rating_02_empty_doctors():
    result = get_average_rating(doctors={}, doctor_id='DOC001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_average_rating_03_none_input_doctors():
    with pytest.raises(TypeError):
        get_average_rating(doctors=None, doctor_id='DOC001')

def test_get_average_rating_04_unmatched_key_doctors():
    result = get_average_rating(doctors={'__edge__': 1}, doctor_id='DOC001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_average_rating_05_empty_string_doctor_id():
    result = get_average_rating(doctors={'DOC001': {'rating': [10, 20, 10]}}, doctor_id='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_average_rating_06_missing_value_doctor_id():
    result = get_average_rating(doctors={'DOC001': {'rating': [10, 20, 10]}}, doctor_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_average_rating_07_none_input_doctor_id():
    result = get_average_rating(doctors={'DOC001': {'rating': [10, 20, 10]}}, doctor_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_average_rating_08_alternate_value_doctor_id():
    result = get_average_rating(doctors={'DOC001': {'rating': [10, 20, 10]}}, doctor_id='DOC001_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_average_rating_09_combined_boundary_inputs():
    result = get_average_rating(doctors={}, doctor_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_average_rating_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_average_rating(doctors=None, doctor_id='DOC001_edge')
