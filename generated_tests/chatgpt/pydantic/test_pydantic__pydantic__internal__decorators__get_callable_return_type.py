from pydantic._internal._decorators import get_callable_return_type
import json
import pytest


def test_get_callable_return_type_01_normal_example():
    result = get_callable_return_type(callable_obj=None)
    assert type(result).__name__ == 'PydanticUndefinedType'

def test_get_callable_return_type_02_empty_value_callable_obj():
    result = get_callable_return_type(callable_obj='')
    assert type(result).__name__ == 'PydanticUndefinedType'

def test_get_callable_return_type_03_zero_value_callable_obj():
    result = get_callable_return_type(callable_obj=0)
    assert type(result).__name__ == 'PydanticUndefinedType'

def test_get_callable_return_type_additional_04_edge_value_callable_obj():
    result = get_callable_return_type(callable_obj=1)
    assert type(result).__name__ == 'PydanticUndefinedType'

def test_get_callable_return_type_additional_05_edge_value_callable_obj():
    result = get_callable_return_type(callable_obj=[])
    assert type(result).__name__ == 'PydanticUndefinedType'

def test_get_callable_return_type_additional_06_edge_value_callable_obj():
    result = get_callable_return_type(callable_obj={})
    assert type(result).__name__ == 'PydanticUndefinedType'

def test_get_callable_return_type_additional_07_edge_value_globalns():
    result = get_callable_return_type(callable_obj=None, globalns='')
    assert type(result).__name__ == 'PydanticUndefinedType'

def test_get_callable_return_type_additional_08_edge_value_globalns():
    result = get_callable_return_type(callable_obj=None, globalns=0)
    assert type(result).__name__ == 'PydanticUndefinedType'

def test_get_callable_return_type_additional_09_edge_value_globalns():
    result = get_callable_return_type(callable_obj=None, globalns=1)
    assert type(result).__name__ == 'PydanticUndefinedType'

def test_get_callable_return_type_additional_10_edge_value_globalns():
    result = get_callable_return_type(callable_obj=None, globalns=[])
    assert type(result).__name__ == 'PydanticUndefinedType'
