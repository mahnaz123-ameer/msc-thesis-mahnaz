from order import get_orders_by_status
import json
import pytest


def test_get_orders_by_status_01_normal_example():
    result = get_orders_by_status(orders={'ORD001': {'status': 'active'}}, status='active')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"ORD001": {"status": "active"}}'

def test_get_orders_by_status_02_empty_orders():
    result = get_orders_by_status(orders={}, status='active')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_orders_by_status_03_none_input_orders():
    with pytest.raises(AttributeError):
        get_orders_by_status(orders=None, status='active')

def test_get_orders_by_status_04_unmatched_key_orders():
    with pytest.raises(TypeError):
        get_orders_by_status(orders={'__edge__': 1}, status='active')

def test_get_orders_by_status_05_empty_string_status():
    result = get_orders_by_status(orders={'ORD001': {'status': 'active'}}, status='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_orders_by_status_06_missing_value_status():
    result = get_orders_by_status(orders={'ORD001': {'status': 'active'}}, status='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_orders_by_status_07_none_input_status():
    result = get_orders_by_status(orders={'ORD001': {'status': 'active'}}, status=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_orders_by_status_08_alternate_value_status():
    result = get_orders_by_status(orders={'ORD001': {'status': 'active'}}, status='active_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_orders_by_status_09_combined_boundary_inputs():
    result = get_orders_by_status(orders={}, status='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_orders_by_status_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_orders_by_status(orders=None, status='active_edge')
