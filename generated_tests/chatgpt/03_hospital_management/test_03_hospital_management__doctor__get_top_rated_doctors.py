from doctor import get_top_rated_doctors
import json
import pytest


def test_get_top_rated_doctors_01_normal_example():
    result = get_top_rated_doctors(doctors={'DOC001': {'rating': [10, 20, 10]}})
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["DOC001", 13.33]]'

def test_get_top_rated_doctors_02_empty_doctors():
    result = get_top_rated_doctors(doctors={})
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_rated_doctors_03_none_input_doctors():
    with pytest.raises(TypeError):
        get_top_rated_doctors(doctors=None)

def test_get_top_rated_doctors_04_unmatched_key_doctors():
    with pytest.raises(TypeError):
        get_top_rated_doctors(doctors={'__edge__': 1})

def test_get_top_rated_doctors_05_zero_top_n():
    result = get_top_rated_doctors(doctors={'DOC001': {'rating': [10, 20, 10]}}, top_n=0)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_rated_doctors_06_one_top_n():
    result = get_top_rated_doctors(doctors={'DOC001': {'rating': [10, 20, 10]}}, top_n=1)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["DOC001", 13.33]]'

def test_get_top_rated_doctors_07_top_n():
    result = get_top_rated_doctors(doctors={'DOC001': {'rating': [10, 20, 10]}}, top_n=10)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["DOC001", 13.33]]'

def test_get_top_rated_doctors_08_top_n():
    result = get_top_rated_doctors(doctors={'DOC001': {'rating': [10, 20, 10]}}, top_n=100)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["DOC001", 13.33]]'

def test_get_top_rated_doctors_09_negative_top_n():
    result = get_top_rated_doctors(doctors={'DOC001': {'rating': [10, 20, 10]}}, top_n=-1)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_rated_doctors_10_lower_boundary_top_n():
    result = get_top_rated_doctors(doctors={'DOC001': {'rating': [10, 20, 10]}}, top_n=4)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["DOC001", 13.33]]'
