from lab import cancel_lab_order
import json
import pytest


def test_cancel_lab_order_01_normal_example():
    result = cancel_lab_order(lab_orders={'ORD001': {'status': 'active'}}, order_id='ORD001')
    assert type(result).__name__ == 'tuple'

def test_cancel_lab_order_02_empty_lab_orders():
    result = cancel_lab_order(lab_orders={}, order_id='ORD001')
    assert type(result).__name__ == 'tuple'

def test_cancel_lab_order_03_none_input_lab_orders():
    with pytest.raises(TypeError):
        cancel_lab_order(lab_orders=None, order_id='ORD001')

def test_cancel_lab_order_04_unmatched_key_lab_orders():
    result = cancel_lab_order(lab_orders={'__edge__': 1}, order_id='ORD001')
    assert type(result).__name__ == 'tuple'

def test_cancel_lab_order_05_empty_string_order_id():
    result = cancel_lab_order(lab_orders={'ORD001': {'status': 'active'}}, order_id='')
    assert type(result).__name__ == 'tuple'

def test_cancel_lab_order_06_missing_value_order_id():
    result = cancel_lab_order(lab_orders={'ORD001': {'status': 'active'}}, order_id='__missing__')
    assert type(result).__name__ == 'tuple'

def test_cancel_lab_order_07_none_input_order_id():
    result = cancel_lab_order(lab_orders={'ORD001': {'status': 'active'}}, order_id=None)
    assert type(result).__name__ == 'tuple'

def test_cancel_lab_order_08_alternate_value_order_id():
    result = cancel_lab_order(lab_orders={'ORD001': {'status': 'active'}}, order_id='ORD001_edge')
    assert type(result).__name__ == 'tuple'

def test_cancel_lab_order_09_reason():
    result = cancel_lab_order(lab_orders={'ORD001': {'status': 'active'}}, order_id='ORD001', reason='Requested by user')
    assert type(result).__name__ == 'tuple'

def test_cancel_lab_order_10_missing_value_reason():
    result = cancel_lab_order(lab_orders={'ORD001': {'status': 'active'}}, order_id='ORD001', reason='__missing__')
    assert type(result).__name__ == 'tuple'
