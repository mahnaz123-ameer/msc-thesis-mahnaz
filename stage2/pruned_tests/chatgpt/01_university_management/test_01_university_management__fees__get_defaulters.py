from fees import get_defaulters
import json
import pytest


def test_get_defaulters_01_normal_example():
    result = get_defaulters(payments={'PAY001': {'1': 10}}, students=[], semester=1, required_amount=1000)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_defaulters_02_empty_payments():
    result = get_defaulters(payments={}, students=[], semester=1, required_amount=1000)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_defaulters_03_none_input_payments():
    result = get_defaulters(payments=None, students=[], semester=1, required_amount=1000)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_defaulters_04_unmatched_key_payments():
    result = get_defaulters(payments={'__edge__': 1}, students=[], semester=1, required_amount=1000)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_defaulters_05_list_of_numbers_students():
    result = get_defaulters(payments={'PAY001': {'1': 10}}, students=[1, 2, 3], semester=1, required_amount=1000)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[[1, 0, 1000], [2, 0, 1000], [3, 0, 1000]]'

def test_get_defaulters_06_list_of_texts_students():
    result = get_defaulters(payments={'PAY001': {'1': 10}}, students=['a', 'b'], semester=1, required_amount=1000)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["a", 0, 1000], ["b", 0, 1000]]'

def test_get_defaulters_07_none_input_students():
    with pytest.raises(TypeError):
        get_defaulters(payments={'PAY001': {'1': 10}}, students=None, semester=1, required_amount=1000)

def test_get_defaulters_08_single_element_students():
    result = get_defaulters(payments={'PAY001': {'1': 10}}, students=[1], semester=1, required_amount=1000)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[[1, 0, 1000]]'

def test_get_defaulters_09_duplicate_elements_students():
    result = get_defaulters(payments={'PAY001': {'1': 10}}, students=[1, 1], semester=1, required_amount=1000)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[[1, 0, 1000], [1, 0, 1000]]'

def test_get_defaulters_10_zero_semester():
    result = get_defaulters(payments={'PAY001': {'1': 10}}, students=[], semester=0, required_amount=1000)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'
