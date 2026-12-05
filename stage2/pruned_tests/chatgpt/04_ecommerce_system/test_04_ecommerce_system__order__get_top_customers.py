from order import get_top_customers
import json
import pytest


def test_get_top_customers_01_normal_example():
    result = get_top_customers(orders={'ORD001': {'status': 'active', 'user_id': 'USE001', 'total': 10}})
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_customers_02_empty_orders():
    result = get_top_customers(orders={})
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_customers_03_none_input_orders():
    with pytest.raises(AttributeError):
        get_top_customers(orders=None)

def test_get_top_customers_04_unmatched_key_orders():
    with pytest.raises(TypeError):
        get_top_customers(orders={'__edge__': 1})

def test_get_top_customers_05_top_n():
    result = get_top_customers(orders={'ORD001': {'status': 'active', 'user_id': 'USE001', 'total': 10}}, top_n=5)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_customers_06_zero_top_n():
    result = get_top_customers(orders={'ORD001': {'status': 'active', 'user_id': 'USE001', 'total': 10}}, top_n=0)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_customers_07_one_top_n():
    result = get_top_customers(orders={'ORD001': {'status': 'active', 'user_id': 'USE001', 'total': 10}}, top_n=1)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_customers_08_top_n():
    result = get_top_customers(orders={'ORD001': {'status': 'active', 'user_id': 'USE001', 'total': 10}}, top_n=100)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_customers_09_negative_top_n():
    result = get_top_customers(orders={'ORD001': {'status': 'active', 'user_id': 'USE001', 'total': 10}}, top_n=-1)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_customers_10_lower_boundary_top_n():
    result = get_top_customers(orders={'ORD001': {'status': 'active', 'user_id': 'USE001', 'total': 10}}, top_n=9)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'
