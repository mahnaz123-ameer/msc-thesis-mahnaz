from order import update_order_status
import json
import pytest


def test_update_order_status_01_normal_example():
    result = update_order_status(orders={'ORD001': {'status': 'active'}}, order_id='ORD001', new_status='placed')
    assert type(result).__name__ == 'tuple'

def test_update_order_status_02_empty_orders():
    result = update_order_status(orders={}, order_id='ORD001', new_status='placed')
    assert type(result).__name__ == 'tuple'

def test_update_order_status_03_none_input_orders():
    with pytest.raises(TypeError):
        update_order_status(orders=None, order_id='ORD001', new_status='placed')

def test_update_order_status_04_unmatched_key_orders():
    result = update_order_status(orders={'__edge__': 1}, order_id='ORD001', new_status='placed')
    assert type(result).__name__ == 'tuple'

def test_update_order_status_05_empty_string_order_id():
    result = update_order_status(orders={'ORD001': {'status': 'active'}}, order_id='', new_status='placed')
    assert type(result).__name__ == 'tuple'

def test_update_order_status_06_missing_value_order_id():
    result = update_order_status(orders={'ORD001': {'status': 'active'}}, order_id='__missing__', new_status='placed')
    assert type(result).__name__ == 'tuple'

def test_update_order_status_07_none_input_order_id():
    result = update_order_status(orders={'ORD001': {'status': 'active'}}, order_id=None, new_status='placed')
    assert type(result).__name__ == 'tuple'

def test_update_order_status_08_alternate_value_order_id():
    result = update_order_status(orders={'ORD001': {'status': 'active'}}, order_id='ORD001_edge', new_status='placed')
    assert type(result).__name__ == 'tuple'

def test_update_order_status_09_allowed_value_new_status():
    result = update_order_status(orders={'ORD001': {'status': 'active'}}, order_id='ORD001', new_status='confirmed')
    assert type(result).__name__ == 'tuple'

def test_update_order_status_10_allowed_value_new_status():
    result = update_order_status(orders={'ORD001': {'status': 'active'}}, order_id='ORD001', new_status='packed')
    assert type(result).__name__ == 'tuple'
