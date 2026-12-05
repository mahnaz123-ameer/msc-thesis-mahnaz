from rating import get_average_rating
import json
import pytest


def test_get_average_rating_01_normal_example():
    result = get_average_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id='USE001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.0'

def test_get_average_rating_02_empty_ratings():
    result = get_average_rating(ratings={}, user_id='USE001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.0'

def test_get_average_rating_03_none_input_ratings():
    with pytest.raises(AttributeError):
        get_average_rating(ratings=None, user_id='USE001')

def test_get_average_rating_04_unmatched_key_ratings():
    with pytest.raises(TypeError):
        get_average_rating(ratings={'__edge__': 1}, user_id='USE001')

def test_get_average_rating_05_empty_string_user_id():
    result = get_average_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id='')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.0'

def test_get_average_rating_06_missing_value_user_id():
    result = get_average_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id='__missing__')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.0'

def test_get_average_rating_07_none_input_user_id():
    result = get_average_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id=None)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.0'

def test_get_average_rating_08_alternate_value_user_id():
    result = get_average_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id='USE001_edge')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.0'

def test_get_average_rating_09_user_type():
    result = get_average_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id='USE001', user_type='standard')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.0'

def test_get_average_rating_10_empty_string_user_type():
    result = get_average_rating(ratings={'RAT001': {'score': 85, 'to_id': 'TO001', 'type': 'standard'}}, user_id='USE001', user_type='')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.0'
