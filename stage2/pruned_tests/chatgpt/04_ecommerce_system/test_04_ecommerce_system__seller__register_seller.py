from seller import register_seller
import json
import pytest


def test_register_seller_01_normal_example():
    result = register_seller(sellers={}, seller_id='SEL001', name='Alice', shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_register_seller_02_none_input_sellers():
    with pytest.raises(TypeError):
        register_seller(sellers=None, seller_id='SEL001', name='Alice', shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')

def test_register_seller_03_unmatched_key_sellers():
    result = register_seller(sellers={'__edge__': 1}, seller_id='SEL001', name='Alice', shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_register_seller_04_empty_string_seller_id():
    result = register_seller(sellers={}, seller_id='', name='Alice', shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_register_seller_05_missing_value_seller_id():
    result = register_seller(sellers={}, seller_id='__missing__', name='Alice', shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_register_seller_06_none_input_seller_id():
    result = register_seller(sellers={}, seller_id=None, name='Alice', shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_register_seller_07_alternate_value_seller_id():
    result = register_seller(sellers={}, seller_id='SEL001_edge', name='Alice', shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_register_seller_08_empty_string_name():
    result = register_seller(sellers={}, seller_id='SEL001', name='', shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_register_seller_09_missing_value_name():
    result = register_seller(sellers={}, seller_id='SEL001', name='__missing__', shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'

def test_register_seller_10_none_input_name():
    result = register_seller(sellers={}, seller_id='SEL001', name=None, shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'
