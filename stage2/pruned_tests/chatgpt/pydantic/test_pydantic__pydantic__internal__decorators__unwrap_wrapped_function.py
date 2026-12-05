from pydantic._internal._decorators import unwrap_wrapped_function
import pytest


def test_unwrap_wrapped_function_01_baseline_example():
    result = unwrap_wrapped_function(func=None)
    assert type(result).__name__ == 'NoneType'

def test_unwrap_wrapped_function_02_any_type_edge_func():
    result = unwrap_wrapped_function(func='')
    assert type(result).__name__ == 'str'

def test_unwrap_wrapped_function_03_any_type_edge_func():
    result = unwrap_wrapped_function(func=0)
    assert type(result).__name__ == 'int'

def test_unwrap_wrapped_function_04_any_type_edge_func():
    result = unwrap_wrapped_function(func=1)
    assert type(result).__name__ == 'int'

def test_unwrap_wrapped_function_05_any_type_edge_func():
    result = unwrap_wrapped_function(func=-1)
    assert type(result).__name__ == 'int'

def test_unwrap_wrapped_function_06_any_type_edge_func():
    result = unwrap_wrapped_function(func=0.5)
    assert type(result).__name__ == 'float'

def test_unwrap_wrapped_function_07_any_type_edge_func():
    result = unwrap_wrapped_function(func='x')
    assert type(result).__name__ == 'str'

def test_unwrap_wrapped_function_08_any_type_edge_func():
    result = unwrap_wrapped_function(func='1')
    assert type(result).__name__ == 'str'

def test_unwrap_wrapped_function_09_any_type_edge_func():
    result = unwrap_wrapped_function(func=[])
    assert type(result).__name__ == 'list'

def test_unwrap_wrapped_function_10_any_type_edge_func():
    result = unwrap_wrapped_function(func=[1])
    assert type(result).__name__ == 'list'

def test_unwrap_wrapped_function_11_any_type_edge_func():
    result = unwrap_wrapped_function(func=[1, 2])
    assert type(result).__name__ == 'list'

def test_unwrap_wrapped_function_12_any_type_edge_func():
    result = unwrap_wrapped_function(func={})
    assert type(result).__name__ == 'dict'

def test_unwrap_wrapped_function_13_any_type_edge_func():
    result = unwrap_wrapped_function(func={'x': 1})
    assert type(result).__name__ == 'dict'

def test_unwrap_wrapped_function_14_any_type_edge_func():
    result = unwrap_wrapped_function(func={'items': []})
    assert type(result).__name__ == 'dict'

def test_unwrap_wrapped_function_15_no_unwrap_partial():
    result = unwrap_wrapped_function(func=None, unwrap_partial=False)
    assert type(result).__name__ == 'NoneType'

def test_unwrap_wrapped_function_16_boolean_edge_unwrap_partial():
    result = unwrap_wrapped_function(func=None, unwrap_partial=None)
    assert type(result).__name__ == 'NoneType'

def test_unwrap_wrapped_function_17_boolean_edge_unwrap_partial():
    result = unwrap_wrapped_function(func=None, unwrap_partial='true')
    assert type(result).__name__ == 'NoneType'

def test_unwrap_wrapped_function_18_boolean_edge_unwrap_partial():
    result = unwrap_wrapped_function(func=None, unwrap_partial='false')
    assert type(result).__name__ == 'NoneType'

def test_unwrap_wrapped_function_19_no_unwrap_class_static_method():
    result = unwrap_wrapped_function(func=None, unwrap_class_static_method=False)
    assert type(result).__name__ == 'NoneType'

def test_unwrap_wrapped_function_20_boolean_edge_unwrap_class_stat():
    result = unwrap_wrapped_function(func=None, unwrap_class_static_method=None)
    assert type(result).__name__ == 'NoneType'
