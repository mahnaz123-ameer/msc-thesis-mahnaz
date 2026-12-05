from pydantic._internal._namespace_utils import get_module_ns_of
import json
import pytest


def test_get_module_ns_of_01_normal_example():
    result = get_module_ns_of(obj=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_module_ns_of_02_empty_value_obj():
    result = get_module_ns_of(obj='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_module_ns_of_03_zero_value_obj():
    result = get_module_ns_of(obj=0)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_module_ns_of_additional_04_edge_value_obj():
    result = get_module_ns_of(obj=1)
    assert type(result).__name__ == 'dict'

def test_get_module_ns_of_additional_05_edge_value_obj():
    result = get_module_ns_of(obj=[])
    assert type(result).__name__ == 'dict'

def test_get_module_ns_of_additional_06_edge_value_obj():
    result = get_module_ns_of(obj={})
    assert type(result).__name__ == 'dict'

def test_get_module_ns_of_edge_07():
    result = get_module_ns_of(obj=-1)
    assert type(result).__name__ == 'dict'


def test_get_module_ns_of_edge_08():
    result = get_module_ns_of(obj=1.5)
    assert type(result).__name__ == 'dict'


def test_get_module_ns_of_edge_09():
    result = get_module_ns_of(obj=True)
    assert type(result).__name__ == 'dict'


def test_get_module_ns_of_edge_10():
    result = get_module_ns_of(obj=False)
    assert type(result).__name__ == 'dict'
