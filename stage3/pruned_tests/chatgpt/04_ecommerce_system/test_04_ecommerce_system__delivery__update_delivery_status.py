from delivery import update_delivery_status
import json
import pytest


def test_update_delivery_status_01_normal_example():
    result = update_delivery_status(deliveries={'DEL001': {'status': 'active', 'current_location': 'sample'}}, delivery_id='DEL001', new_status='dispatched')
    assert type(result).__name__ == 'tuple'

def test_update_delivery_status_02_empty_deliveries():
    result = update_delivery_status(deliveries={}, delivery_id='DEL001', new_status='dispatched')
    assert type(result).__name__ == 'tuple'

def test_update_delivery_status_03_none_input_deliveries():
    with pytest.raises(TypeError):
        update_delivery_status(deliveries=None, delivery_id='DEL001', new_status='dispatched')

def test_update_delivery_status_04_unmatched_key_deliveries():
    result = update_delivery_status(deliveries={'__edge__': 1}, delivery_id='DEL001', new_status='dispatched')
    assert type(result).__name__ == 'tuple'

def test_update_delivery_status_05_empty_string_delivery_id():
    result = update_delivery_status(deliveries={'DEL001': {'status': 'active', 'current_location': 'sample'}}, delivery_id='', new_status='dispatched')
    assert type(result).__name__ == 'tuple'


def test_update_delivery_status_07_none_input_delivery_id():
    result = update_delivery_status(deliveries={'DEL001': {'status': 'active', 'current_location': 'sample'}}, delivery_id=None, new_status='dispatched')
    assert type(result).__name__ == 'tuple'



