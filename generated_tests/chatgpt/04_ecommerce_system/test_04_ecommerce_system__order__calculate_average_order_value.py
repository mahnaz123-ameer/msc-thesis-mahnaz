from order import calculate_average_order_value
import json
import pytest


def test_calculate_average_order_value_01_normal_example():
    result = calculate_average_order_value(orders={'ORD001': {'total': 'sample', 'status': 'active'}})
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_average_order_value_02_empty_orders():
    result = calculate_average_order_value(orders={})
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_average_order_value_03_none_input_orders():
    with pytest.raises(AttributeError):
        calculate_average_order_value(orders=None)

def test_calculate_average_order_value_04_unmatched_key_orders():
    with pytest.raises(TypeError):
        calculate_average_order_value(orders={'__edge__': 1})

def test_calculate_average_order_value_additional_05_alternate_mapping_orders():
    with pytest.raises(TypeError):
        calculate_average_order_value(orders={'__case_0__': 0})

def test_calculate_average_order_value_additional_06_alternate_mapping_orders():
    with pytest.raises(TypeError):
        calculate_average_order_value(orders={'__case_1__': 1})

def test_calculate_average_order_value_additional_07_alternate_mapping_orders():
    with pytest.raises(TypeError):
        calculate_average_order_value(orders={'__case_2__': 2})

def test_calculate_average_order_value_additional_08_alternate_mapping_orders():
    with pytest.raises(TypeError):
        calculate_average_order_value(orders={'__case_3__': 3})

def test_calculate_average_order_value_additional_09_alternate_mapping_orders():
    with pytest.raises(TypeError):
        calculate_average_order_value(orders={'__case_4__': 4})

def test_calculate_average_order_value_additional_10_alternate_mapping_orders():
    with pytest.raises(TypeError):
        calculate_average_order_value(orders={'__case_5__': 5})
