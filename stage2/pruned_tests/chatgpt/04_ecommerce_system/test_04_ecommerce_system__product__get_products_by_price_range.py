from product import get_products_by_price_range
import json
import pytest


def test_get_products_by_price_range_01_normal_example():
    result = get_products_by_price_range(products={'PRO001': {'active': True, 'price': 250}}, min_price=250, max_price=250)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"active": true, "price": 250}}'

def test_get_products_by_price_range_02_empty_products():
    result = get_products_by_price_range(products={}, min_price=250, max_price=250)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_products_by_price_range_03_none_input_products():
    with pytest.raises(AttributeError):
        get_products_by_price_range(products=None, min_price=250, max_price=250)

def test_get_products_by_price_range_04_unmatched_key_products():
    with pytest.raises(TypeError):
        get_products_by_price_range(products={'__edge__': 1}, min_price=250, max_price=250)

def test_get_products_by_price_range_05_zero_min_price():
    result = get_products_by_price_range(products={'PRO001': {'active': True, 'price': 250}}, min_price=0, max_price=250)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"active": true, "price": 250}}'

def test_get_products_by_price_range_06_one_min_price():
    result = get_products_by_price_range(products={'PRO001': {'active': True, 'price': 250}}, min_price=1, max_price=250)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"active": true, "price": 250}}'

def test_get_products_by_price_range_07_min_price():
    result = get_products_by_price_range(products={'PRO001': {'active': True, 'price': 250}}, min_price=10, max_price=250)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"active": true, "price": 250}}'

def test_get_products_by_price_range_08_min_price():
    result = get_products_by_price_range(products={'PRO001': {'active': True, 'price': 250}}, min_price=100, max_price=250)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"active": true, "price": 250}}'

def test_get_products_by_price_range_09_negative_min_price():
    result = get_products_by_price_range(products={'PRO001': {'active': True, 'price': 250}}, min_price=-1, max_price=250)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"active": true, "price": 250}}'

def test_get_products_by_price_range_10_lower_boundary_min_price():
    result = get_products_by_price_range(products={'PRO001': {'active': True, 'price': 250}}, min_price=249, max_price=250)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"active": true, "price": 250}}'
