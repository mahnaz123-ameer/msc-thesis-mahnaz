from lab import get_abnormal_results
import json
import pytest


def test_get_abnormal_results_01_normal_example():
    result = get_abnormal_results(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}}}, order_id='ORD001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_abnormal_results_02_empty_lab_orders():
    result = get_abnormal_results(lab_orders={}, order_id='ORD001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_abnormal_results_03_none_input_lab_orders():
    with pytest.raises(TypeError):
        get_abnormal_results(lab_orders=None, order_id='ORD001')

def test_get_abnormal_results_04_unmatched_key_lab_orders():
    result = get_abnormal_results(lab_orders={'__edge__': 1}, order_id='ORD001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_abnormal_results_05_empty_string_order_id():
    result = get_abnormal_results(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}}}, order_id='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_abnormal_results_06_missing_value_order_id():
    result = get_abnormal_results(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}}}, order_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_abnormal_results_07_none_input_order_id():
    result = get_abnormal_results(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}}}, order_id=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_abnormal_results_08_alternate_value_order_id():
    result = get_abnormal_results(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}}}, order_id='ORD001_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_abnormal_results_09_combined_boundary_inputs():
    result = get_abnormal_results(lab_orders={}, order_id='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_abnormal_results_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_abnormal_results(lab_orders=None, order_id='ORD001_edge')
