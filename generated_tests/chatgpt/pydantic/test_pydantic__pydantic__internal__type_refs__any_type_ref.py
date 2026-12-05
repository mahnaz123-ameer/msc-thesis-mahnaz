from pydantic._internal._type_refs import any_type_ref
import json
import pytest


def test_any_type_ref_01_normal_example():
    result = any_type_ref(type_=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"<No __module__>.<No __qualname__: None>:4368758856"'

def test_any_type_ref_02_empty_value_type():
    result = any_type_ref(type_='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"<No __module__>.<No __qualname__: >:4362928888"'

def test_any_type_ref_03_zero_value_type():
    result = any_type_ref(type_=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"<No __module__>.<No __qualname__: 0>:4365021120"'

def test_any_type_ref_04_empty_value_origin():
    result = any_type_ref(type_=None, origin='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"<No __module__>.<No __qualname__: >:4329997048"'

def test_any_type_ref_05_zero_value_origin():
    result = any_type_ref(type_=None, origin=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"<No __module__>.<No __qualname__: 0>:4363251648"'

def test_any_type_ref_06_combined_boundary_inputs():
    result = any_type_ref(type_='', origin=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"<No __module__>.<No __qualname__: 0>:4397313984"'

def test_any_type_ref_07_combined_boundary_inputs():
    result = any_type_ref(type_=0, origin=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"<No __module__>.<No __qualname__: 0>:4394561472"'
