from rating import get_recent_ratings
import json
import pytest


def test_get_recent_ratings_01_normal_example():
    result = get_recent_ratings(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard'}}, user_id='USE001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_recent_ratings_02_empty_ratings():
    result = get_recent_ratings(ratings={}, user_id='USE001')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_recent_ratings_03_none_input_ratings():
    with pytest.raises(AttributeError):
        get_recent_ratings(ratings=None, user_id='USE001')

def test_get_recent_ratings_04_unmatched_key_ratings():
    with pytest.raises(TypeError):
        get_recent_ratings(ratings={'__edge__': 1}, user_id='USE001')

def test_get_recent_ratings_05_empty_string_user_id():
    result = get_recent_ratings(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard'}}, user_id='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_recent_ratings_06_missing_value_user_id():
    result = get_recent_ratings(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard'}}, user_id='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_recent_ratings_07_none_input_user_id():
    result = get_recent_ratings(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard'}}, user_id=None)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_recent_ratings_08_alternate_value_user_id():
    result = get_recent_ratings(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard'}}, user_id='USE001_edge')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_recent_ratings_09_user_type():
    result = get_recent_ratings(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard'}}, user_id='USE001', user_type='standard')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_recent_ratings_10_empty_string_user_type():
    result = get_recent_ratings(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard'}}, user_id='USE001', user_type='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'
