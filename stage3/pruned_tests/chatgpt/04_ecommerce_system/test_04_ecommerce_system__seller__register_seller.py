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



def test_register_seller_06_none_input_seller_id():
    result = register_seller(sellers={}, seller_id=None, name='Alice', shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'




def test_register_seller_10_none_input_name():
    result = register_seller(sellers={}, seller_id='SEL001', name=None, shop_name='Alice', category='general', phone='01700000000', email='alice@example.com')
    assert type(result).__name__ == 'tuple'
