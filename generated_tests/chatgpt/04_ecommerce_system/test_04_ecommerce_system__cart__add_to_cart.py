from cart import add_to_cart
import json
import pytest


def test_add_to_cart_01_normal_example():
    result = add_to_cart(carts={'USE001': {'PRO001': {'quantity': 2}}}, user_id='USE001', product_id='PRO001', quantity=2, price=250)
    assert type(result).__name__ == 'tuple'

def test_add_to_cart_02_empty_carts():
    result = add_to_cart(carts={}, user_id='USE001', product_id='PRO001', quantity=2, price=250)
    assert type(result).__name__ == 'tuple'

def test_add_to_cart_03_none_input_carts():
    with pytest.raises(TypeError):
        add_to_cart(carts=None, user_id='USE001', product_id='PRO001', quantity=2, price=250)

def test_add_to_cart_04_unmatched_key_carts():
    result = add_to_cart(carts={'__edge__': 1}, user_id='USE001', product_id='PRO001', quantity=2, price=250)
    assert type(result).__name__ == 'tuple'

def test_add_to_cart_05_empty_string_user_id():
    result = add_to_cart(carts={'USE001': {'PRO001': {'quantity': 2}}}, user_id='', product_id='PRO001', quantity=2, price=250)
    assert type(result).__name__ == 'tuple'

def test_add_to_cart_06_missing_value_user_id():
    result = add_to_cart(carts={'USE001': {'PRO001': {'quantity': 2}}}, user_id='__missing__', product_id='PRO001', quantity=2, price=250)
    assert type(result).__name__ == 'tuple'

def test_add_to_cart_07_none_input_user_id():
    result = add_to_cart(carts={'USE001': {'PRO001': {'quantity': 2}}}, user_id=None, product_id='PRO001', quantity=2, price=250)
    assert type(result).__name__ == 'tuple'

def test_add_to_cart_08_alternate_value_user_id():
    result = add_to_cart(carts={'USE001': {'PRO001': {'quantity': 2}}}, user_id='USE001_edge', product_id='PRO001', quantity=2, price=250)
    assert type(result).__name__ == 'tuple'

def test_add_to_cart_09_empty_string_product_id():
    result = add_to_cart(carts={'USE001': {'PRO001': {'quantity': 2}}}, user_id='USE001', product_id='', quantity=2, price=250)
    assert type(result).__name__ == 'tuple'

def test_add_to_cart_10_missing_value_product_id():
    result = add_to_cart(carts={'USE001': {'PRO001': {'quantity': 2}}}, user_id='USE001', product_id='__missing__', quantity=2, price=250)
    assert type(result).__name__ == 'tuple'
