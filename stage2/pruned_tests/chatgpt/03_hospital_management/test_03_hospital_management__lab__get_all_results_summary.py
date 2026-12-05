from lab import get_all_results_summary
import json
import pytest


def test_get_all_results_summary_01_normal_example():
    result = get_all_results_summary(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}, 'tests': []}}, order_id='ORD001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"total_tests": 1, "normal": 1, "abnormal": 0, "pending": -1}'

def test_get_all_results_summary_02_empty_lab_orders():
    result = get_all_results_summary(lab_orders={}, order_id='ORD001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_all_results_summary_03_none_input_lab_orders():
    with pytest.raises(TypeError):
        get_all_results_summary(lab_orders=None, order_id='ORD001')

def test_get_all_results_summary_04_unmatched_key_lab_orders():
    result = get_all_results_summary(lab_orders={'__edge__': 1}, order_id='ORD001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_all_results_summary_05_empty_string_order_id():
    result = get_all_results_summary(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}, 'tests': []}}, order_id='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_all_results_summary_06_missing_value_order_id():
    result = get_all_results_summary(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}, 'tests': []}}, order_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_all_results_summary_07_none_input_order_id():
    result = get_all_results_summary(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}, 'tests': []}}, order_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_all_results_summary_08_alternate_value_order_id():
    result = get_all_results_summary(lab_orders={'ORD001': {'results': {'key1': {'is_normal': True}}, 'tests': []}}, order_id='ORD001_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_all_results_summary_09_combined_boundary_inputs():
    result = get_all_results_summary(lab_orders={}, order_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_all_results_summary_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_all_results_summary(lab_orders=None, order_id='ORD001_edge')
