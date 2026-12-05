from order import cancel_order
import json
import pytest


def test_cancel_order_01_normal_example():
    result = cancel_order(orders={'ORD001': {'status': 'shipped', 'cancellation_reason': 'sample'}}, order_id='ORD001')
    assert type(result).__name__ == 'tuple'

def test_cancel_order_02_empty_orders():
    result = cancel_order(orders={}, order_id='ORD001')
    assert type(result).__name__ == 'tuple'

def test_cancel_order_03_none_input_orders():
    with pytest.raises(TypeError):
        cancel_order(orders=None, order_id='ORD001')

def test_cancel_order_04_unmatched_key_orders():
    result = cancel_order(orders={'__edge__': 1}, order_id='ORD001')
    assert type(result).__name__ == 'tuple'

def test_cancel_order_05_empty_string_order_id():
    result = cancel_order(orders={'ORD001': {'status': 'shipped', 'cancellation_reason': 'sample'}}, order_id='')
    assert type(result).__name__ == 'tuple'

def test_cancel_order_06_missing_value_order_id():
    result = cancel_order(orders={'ORD001': {'status': 'shipped', 'cancellation_reason': 'sample'}}, order_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_cancel_order_07_none_input_order_id():
    result = cancel_order(orders={'ORD001': {'status': 'shipped', 'cancellation_reason': 'sample'}}, order_id=None)
    assert type(result).__name__ == 'tuple'

def test_cancel_order_08_alternate_value_order_id():
    result = cancel_order(orders={'ORD001': {'status': 'shipped', 'cancellation_reason': 'sample'}}, order_id='ORD001_edge')
    assert type(result).__name__ == 'tuple'

def test_cancel_order_09_reason():
    result = cancel_order(orders={'ORD001': {'status': 'shipped', 'cancellation_reason': 'sample'}}, order_id='ORD001', reason='Requested by user')
    assert type(result).__name__ == 'tuple'

def test_cancel_order_10_empty_string_reason():
    result = cancel_order(orders={'ORD001': {'status': 'shipped', 'cancellation_reason': 'sample'}}, order_id='ORD001', reason='')
    assert type(result).__name__ == 'tuple'
