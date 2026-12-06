from rating import get_highly_rated_drivers
import json
import pytest


def test_get_highly_rated_drivers_01_normal_example():
    result = get_highly_rated_drivers(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, drivers=[])
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_highly_rated_drivers_02_empty_ratings():
    result = get_highly_rated_drivers(ratings={}, drivers=[])
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_highly_rated_drivers_03_none_input_ratings():
    result = get_highly_rated_drivers(ratings=None, drivers=[])
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_highly_rated_drivers_04_unmatched_key_ratings():
    result = get_highly_rated_drivers(ratings={'__edge__': 1}, drivers=[])
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_highly_rated_drivers_05_list_of_numbers_drivers():
    result = get_highly_rated_drivers(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, drivers=[1, 2, 3])
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_highly_rated_drivers_06_list_of_texts_drivers():
    result = get_highly_rated_drivers(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, drivers=['a', 'b'])
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_highly_rated_drivers_07_none_input_drivers():
    with pytest.raises(TypeError):
        get_highly_rated_drivers(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, drivers=None)

def test_get_highly_rated_drivers_08_single_element_drivers():
    result = get_highly_rated_drivers(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, drivers=[1])
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_highly_rated_drivers_09_duplicate_elements_drivers():
    result = get_highly_rated_drivers(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, drivers=[1, 1])
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_highly_rated_drivers_10_zero_min_rating():
    result = get_highly_rated_drivers(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, drivers=[], min_rating=0)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'
