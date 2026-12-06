from order import get_pending_orders
import json
import pytest


def test_get_pending_orders_01_normal_example():
    result = get_pending_orders(orders={'ORD001': {'status': 'placed'}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"ORD001": {"status": "placed"}}'

def test_get_pending_orders_02_empty_orders():
    result = get_pending_orders(orders={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_pending_orders_03_none_input_orders():
    with pytest.raises(AttributeError):
        get_pending_orders(orders=None)

def test_get_pending_orders_04_unmatched_key_orders():
    with pytest.raises(TypeError):
        get_pending_orders(orders={'__edge__': 1})






