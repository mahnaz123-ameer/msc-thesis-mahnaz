from product import add_rating
import json
import pytest


def test_add_rating_01_normal_example():
    result = add_rating(products={'PRO001': {'ratings': [4.5, 4.5, 4.5]}}, product_id='PRO001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_02_empty_products():
    result = add_rating(products={}, product_id='PRO001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_03_none_input_products():
    with pytest.raises(TypeError):
        add_rating(products=None, product_id='PRO001', rating=4.5)

def test_add_rating_04_unmatched_key_products():
    result = add_rating(products={'__edge__': 1}, product_id='PRO001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_05_empty_string_product_id():
    result = add_rating(products={'PRO001': {'ratings': [4.5, 4.5, 4.5]}}, product_id='', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_06_missing_value_product_id():
    result = add_rating(products={'PRO001': {'ratings': [4.5, 4.5, 4.5]}}, product_id='__missing__', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_07_none_input_product_id():
    result = add_rating(products={'PRO001': {'ratings': [4.5, 4.5, 4.5]}}, product_id=None, rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_08_alternate_value_product_id():
    result = add_rating(products={'PRO001': {'ratings': [4.5, 4.5, 4.5]}}, product_id='PRO001_edge', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_rating_09_zero_rating():
    result = add_rating(products={'PRO001': {'ratings': [4.5, 4.5, 4.5]}}, product_id='PRO001', rating=0)
    assert type(result).__name__ == 'tuple'

def test_add_rating_10_one_rating():
    result = add_rating(products={'PRO001': {'ratings': [4.5, 4.5, 4.5]}}, product_id='PRO001', rating=1)
    assert type(result).__name__ == 'tuple'
