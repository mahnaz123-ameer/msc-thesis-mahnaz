from order import calculate_order_item_count
import json
import pytest


def test_calculate_order_item_count_01_normal_example():
    result = calculate_order_item_count(order={'items': {'key1': {'quantity': 2}}})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2'

def test_calculate_order_item_count_02_empty_order():
    result = calculate_order_item_count(order={})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_order_item_count_03_none_input_order():
    result = calculate_order_item_count(order=None)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_order_item_count_04_empty_value_order():
    result = calculate_order_item_count(order='')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_order_item_count_05_zero_value_order():
    result = calculate_order_item_count(order=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_order_item_count_additional_06_edge_value_order():
    with pytest.raises(TypeError):
        calculate_order_item_count(order=1)

def test_calculate_order_item_count_additional_07_edge_value_order():
    result = calculate_order_item_count(order=[])
    assert type(result).__name__ == 'int'

def test_calculate_order_item_count_edge_08():
    result = calculate_order_item_count(order={'items': {}})
    assert type(result).__name__ == 'int'


def test_calculate_order_item_count_edge_09():
    result = calculate_order_item_count(order={'items': {'a': {}}})
    assert type(result).__name__ == 'int'


def test_calculate_order_item_count_edge_10():
    result = calculate_order_item_count(order={'items': {'a': {'quantity': 0}}})
    assert type(result).__name__ == 'int'
