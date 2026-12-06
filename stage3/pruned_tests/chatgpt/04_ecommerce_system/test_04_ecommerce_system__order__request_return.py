from order import request_return
import json
import pytest


def test_request_return_01_normal_example():
    result = request_return(orders={'ORD001': {'status': 'delivered', 'return_reason': 'sample'}}, order_id='ORD001', reason='Requested by user')
    assert type(result).__name__ == 'tuple'

def test_request_return_02_empty_orders():
    result = request_return(orders={}, order_id='ORD001', reason='Requested by user')
    assert type(result).__name__ == 'tuple'

def test_request_return_03_none_input_orders():
    with pytest.raises(TypeError):
        request_return(orders=None, order_id='ORD001', reason='Requested by user')

def test_request_return_04_unmatched_key_orders():
    result = request_return(orders={'__edge__': 1}, order_id='ORD001', reason='Requested by user')
    assert type(result).__name__ == 'tuple'

def test_request_return_05_empty_string_order_id():
    result = request_return(orders={'ORD001': {'status': 'delivered', 'return_reason': 'sample'}}, order_id='', reason='Requested by user')
    assert type(result).__name__ == 'tuple'


def test_request_return_07_none_input_order_id():
    result = request_return(orders={'ORD001': {'status': 'delivered', 'return_reason': 'sample'}}, order_id=None, reason='Requested by user')
    assert type(result).__name__ == 'tuple'



