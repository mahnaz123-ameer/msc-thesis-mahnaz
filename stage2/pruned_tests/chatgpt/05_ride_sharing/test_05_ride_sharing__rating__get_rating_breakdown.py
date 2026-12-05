from rating import get_rating_breakdown
import json
import pytest


def test_get_rating_breakdown_01_normal_example():
    result = get_rating_breakdown(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard', 'score': 85}}, user_id='USE001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}'

def test_get_rating_breakdown_02_empty_ratings():
    result = get_rating_breakdown(ratings={}, user_id='USE001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}'

def test_get_rating_breakdown_03_none_input_ratings():
    with pytest.raises(AttributeError):
        get_rating_breakdown(ratings=None, user_id='USE001')

def test_get_rating_breakdown_04_unmatched_key_ratings():
    with pytest.raises(TypeError):
        get_rating_breakdown(ratings={'__edge__': 1}, user_id='USE001')

def test_get_rating_breakdown_05_empty_string_user_id():
    result = get_rating_breakdown(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard', 'score': 85}}, user_id='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}'

def test_get_rating_breakdown_06_missing_value_user_id():
    result = get_rating_breakdown(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard', 'score': 85}}, user_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}'

def test_get_rating_breakdown_07_none_input_user_id():
    result = get_rating_breakdown(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard', 'score': 85}}, user_id=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}'

def test_get_rating_breakdown_08_alternate_value_user_id():
    result = get_rating_breakdown(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard', 'score': 85}}, user_id='USE001_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}'

def test_get_rating_breakdown_09_user_type():
    result = get_rating_breakdown(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard', 'score': 85}}, user_id='USE001', user_type='standard')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}'

def test_get_rating_breakdown_10_empty_string_user_type():
    result = get_rating_breakdown(ratings={'RAT001': {'to_id': 'TO001', 'type': 'standard', 'score': 85}}, user_id='USE001', user_type='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}'
