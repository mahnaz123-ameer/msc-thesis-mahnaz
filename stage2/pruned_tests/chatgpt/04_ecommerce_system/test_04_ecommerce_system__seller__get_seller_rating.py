from seller import get_seller_rating
import json
import pytest


def test_get_seller_rating_01_normal_example():
    result = get_seller_rating(sellers={'SEL001': {'rating': [10, 20, 10]}}, seller_id='SEL001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '13.33'

def test_get_seller_rating_02_empty_sellers():
    result = get_seller_rating(sellers={}, seller_id='SEL001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_seller_rating_03_none_input_sellers():
    with pytest.raises(TypeError):
        get_seller_rating(sellers=None, seller_id='SEL001')

def test_get_seller_rating_04_unmatched_key_sellers():
    result = get_seller_rating(sellers={'__edge__': 1}, seller_id='SEL001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_seller_rating_05_empty_string_seller_id():
    result = get_seller_rating(sellers={'SEL001': {'rating': [10, 20, 10]}}, seller_id='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_seller_rating_06_missing_value_seller_id():
    result = get_seller_rating(sellers={'SEL001': {'rating': [10, 20, 10]}}, seller_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_seller_rating_07_none_input_seller_id():
    result = get_seller_rating(sellers={'SEL001': {'rating': [10, 20, 10]}}, seller_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_seller_rating_08_alternate_value_seller_id():
    result = get_seller_rating(sellers={'SEL001': {'rating': [10, 20, 10]}}, seller_id='SEL001_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_seller_rating_09_combined_boundary_inputs():
    result = get_seller_rating(sellers={}, seller_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_seller_rating_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_seller_rating(sellers=None, seller_id='SEL001_edge')
