from product import add_product
import json
import pytest


def test_add_product_01_normal_example():
    result = add_product(products={}, product_id='PRO001', name='Alice', category='general', price=250, stock=100, seller_id='SEL001')
    assert type(result).__name__ == 'tuple'

def test_add_product_02_none_input_products():
    with pytest.raises(TypeError):
        add_product(products=None, product_id='PRO001', name='Alice', category='general', price=250, stock=100, seller_id='SEL001')

def test_add_product_03_unmatched_key_products():
    result = add_product(products={'__edge__': 1}, product_id='PRO001', name='Alice', category='general', price=250, stock=100, seller_id='SEL001')
    assert type(result).__name__ == 'tuple'

def test_add_product_04_empty_string_product_id():
    result = add_product(products={}, product_id='', name='Alice', category='general', price=250, stock=100, seller_id='SEL001')
    assert type(result).__name__ == 'tuple'

def test_add_product_05_missing_value_product_id():
    result = add_product(products={}, product_id='__missing__', name='Alice', category='general', price=250, stock=100, seller_id='SEL001')
    assert type(result).__name__ == 'tuple'

def test_add_product_06_none_input_product_id():
    result = add_product(products={}, product_id=None, name='Alice', category='general', price=250, stock=100, seller_id='SEL001')
    assert type(result).__name__ == 'tuple'

def test_add_product_07_alternate_value_product_id():
    result = add_product(products={}, product_id='PRO001_edge', name='Alice', category='general', price=250, stock=100, seller_id='SEL001')
    assert type(result).__name__ == 'tuple'

def test_add_product_08_empty_string_name():
    result = add_product(products={}, product_id='PRO001', name='', category='general', price=250, stock=100, seller_id='SEL001')
    assert type(result).__name__ == 'tuple'

def test_add_product_09_missing_value_name():
    result = add_product(products={}, product_id='PRO001', name='__missing__', category='general', price=250, stock=100, seller_id='SEL001')
    assert type(result).__name__ == 'tuple'

def test_add_product_10_none_input_name():
    result = add_product(products={}, product_id='PRO001', name=None, category='general', price=250, stock=100, seller_id='SEL001')
    assert type(result).__name__ == 'tuple'
