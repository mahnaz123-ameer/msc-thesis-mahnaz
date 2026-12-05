from pydantic._internal._generics import get_standard_typevars_map
import json
import pytest


def test_get_standard_typevars_map_01_normal_example():
    result = get_standard_typevars_map(cls=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_standard_typevars_map_02_empty_value_cls():
    result = get_standard_typevars_map(cls='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_standard_typevars_map_03_zero_value_cls():
    result = get_standard_typevars_map(cls=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_standard_typevars_map_additional_04_edge_value_cls():
    result = get_standard_typevars_map(cls=1)
    assert type(result).__name__ == 'NoneType'

def test_get_standard_typevars_map_additional_05_edge_value_cls():
    result = get_standard_typevars_map(cls=[])
    assert type(result).__name__ == 'NoneType'

def test_get_standard_typevars_map_additional_06_edge_value_cls():
    result = get_standard_typevars_map(cls={})
    assert type(result).__name__ == 'NoneType'
