from product import get_average_rating
import json
import pytest


def test_get_average_rating_01_normal_example():
    result = get_average_rating(products={'PRO001': {'ratings': [4.5, 9.0, 4.5]}}, product_id='PRO001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '6.0'

def test_get_average_rating_02_empty_products():
    result = get_average_rating(products={}, product_id='PRO001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_average_rating_03_none_input_products():
    with pytest.raises(TypeError):
        get_average_rating(products=None, product_id='PRO001')

def test_get_average_rating_04_unmatched_key_products():
    result = get_average_rating(products={'__edge__': 1}, product_id='PRO001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_get_average_rating_07_none_input_product_id():
    result = get_average_rating(products={'PRO001': {'ratings': [4.5, 9.0, 4.5]}}, product_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_get_average_rating_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_average_rating(products=None, product_id='PRO001_edge')
