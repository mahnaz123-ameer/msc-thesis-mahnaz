from cart import remove_from_cart
import json
import pytest


def test_remove_from_cart_01_normal_example():
    result = remove_from_cart(carts={'USE001': {'PRO001': {}}}, user_id='USE001', product_id='PRO001')
    assert type(result).__name__ == 'tuple'

def test_remove_from_cart_02_empty_carts():
    result = remove_from_cart(carts={}, user_id='USE001', product_id='PRO001')
    assert type(result).__name__ == 'tuple'

def test_remove_from_cart_03_none_input_carts():
    with pytest.raises(TypeError):
        remove_from_cart(carts=None, user_id='USE001', product_id='PRO001')

def test_remove_from_cart_04_unmatched_key_carts():
    result = remove_from_cart(carts={'__edge__': 1}, user_id='USE001', product_id='PRO001')
    assert type(result).__name__ == 'tuple'

def test_remove_from_cart_05_empty_string_user_id():
    result = remove_from_cart(carts={'USE001': {'PRO001': {}}}, user_id='', product_id='PRO001')
    assert type(result).__name__ == 'tuple'

def test_remove_from_cart_06_missing_value_user_id():
    result = remove_from_cart(carts={'USE001': {'PRO001': {}}}, user_id='__missing__', product_id='PRO001')
    assert type(result).__name__ == 'tuple'

def test_remove_from_cart_07_none_input_user_id():
    result = remove_from_cart(carts={'USE001': {'PRO001': {}}}, user_id=None, product_id='PRO001')
    assert type(result).__name__ == 'tuple'

def test_remove_from_cart_08_alternate_value_user_id():
    result = remove_from_cart(carts={'USE001': {'PRO001': {}}}, user_id='USE001_edge', product_id='PRO001')
    assert type(result).__name__ == 'tuple'

def test_remove_from_cart_09_empty_string_product_id():
    result = remove_from_cart(carts={'USE001': {'PRO001': {}}}, user_id='USE001', product_id='')
    assert type(result).__name__ == 'tuple'

def test_remove_from_cart_10_missing_value_product_id():
    result = remove_from_cart(carts={'USE001': {'PRO001': {}}}, user_id='USE001', product_id='__missing__')
    assert type(result).__name__ == 'tuple'
