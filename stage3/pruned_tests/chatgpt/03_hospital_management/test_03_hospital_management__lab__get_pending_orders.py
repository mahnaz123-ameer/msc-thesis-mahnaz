from lab import get_pending_orders
import json
import pytest


def test_get_pending_orders_01_normal_example():
    result = get_pending_orders(lab_orders={'LO001': {'status': 'pending'}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"LO001": {"status": "pending"}}'

def test_get_pending_orders_02_empty_lab_orders():
    result = get_pending_orders(lab_orders={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_pending_orders_03_none_input_lab_orders():
    with pytest.raises(AttributeError):
        get_pending_orders(lab_orders=None)

def test_get_pending_orders_04_unmatched_key_lab_orders():
    with pytest.raises(TypeError):
        get_pending_orders(lab_orders={'__edge__': 1})






