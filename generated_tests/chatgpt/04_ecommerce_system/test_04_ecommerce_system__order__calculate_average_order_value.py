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
