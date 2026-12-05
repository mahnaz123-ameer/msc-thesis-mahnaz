from seller import add_seller_rating
import json
import pytest


def test_add_seller_rating_01_normal_example():
    result = add_seller_rating(sellers={'SEL001': {'rating': []}}, seller_id='SEL001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_seller_rating_02_empty_sellers():
    result = add_seller_rating(sellers={}, seller_id='SEL001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_seller_rating_03_none_input_sellers():
    with pytest.raises(TypeError):
        add_seller_rating(sellers=None, seller_id='SEL001', rating=4.5)

def test_add_seller_rating_04_unmatched_key_sellers():
    result = add_seller_rating(sellers={'__edge__': 1}, seller_id='SEL001', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_seller_rating_05_empty_string_seller_id():
    result = add_seller_rating(sellers={'SEL001': {'rating': []}}, seller_id='', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_seller_rating_06_missing_value_seller_id():
    result = add_seller_rating(sellers={'SEL001': {'rating': []}}, seller_id='__missing__', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_seller_rating_07_none_input_seller_id():
    result = add_seller_rating(sellers={'SEL001': {'rating': []}}, seller_id=None, rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_seller_rating_08_alternate_value_seller_id():
    result = add_seller_rating(sellers={'SEL001': {'rating': []}}, seller_id='SEL001_edge', rating=4.5)
    assert type(result).__name__ == 'tuple'

def test_add_seller_rating_09_zero_rating():
    result = add_seller_rating(sellers={'SEL001': {'rating': []}}, seller_id='SEL001', rating=0)
    assert type(result).__name__ == 'tuple'

def test_add_seller_rating_10_one_rating():
    result = add_seller_rating(sellers={'SEL001': {'rating': []}}, seller_id='SEL001', rating=1)
    assert type(result).__name__ == 'tuple'
