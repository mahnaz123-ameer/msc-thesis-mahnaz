from pydantic._internal._generics import replace_types
import pytest


def test_replace_types_01_baseline_example():
    result = replace_types(type_=None, type_map={})
    assert type(result).__name__ == 'NoneType'

def test_replace_types_02_any_type_edge_type():
    result = replace_types(type_='', type_map={})
    assert type(result).__name__ == 'str'

def test_replace_types_03_any_type_edge_type():
    result = replace_types(type_=0, type_map={})
    assert type(result).__name__ == 'int'

def test_replace_types_04_any_type_edge_type():
    result = replace_types(type_=1, type_map={})
    assert type(result).__name__ == 'int'

def test_replace_types_05_any_type_edge_type():
    result = replace_types(type_=-1, type_map={})
    assert type(result).__name__ == 'int'

def test_replace_types_06_any_type_edge_type():
    result = replace_types(type_=0.5, type_map={})
    assert type(result).__name__ == 'float'

def test_replace_types_07_any_type_edge_type():
    result = replace_types(type_='x', type_map={})
    assert type(result).__name__ == 'str'

def test_replace_types_08_any_type_edge_type():
    result = replace_types(type_='1', type_map={})
    assert type(result).__name__ == 'str'

def test_replace_types_09_any_type_edge_type():
    result = replace_types(type_=[], type_map={})
    assert type(result).__name__ == 'list'

def test_replace_types_10_any_type_edge_type():
    result = replace_types(type_=[1], type_map={})
    assert type(result).__name__ == 'list'

def test_replace_types_11_any_type_edge_type():
    result = replace_types(type_=[1, 2], type_map={})
    assert type(result).__name__ == 'list'

def test_replace_types_12_any_type_edge_type():
    result = replace_types(type_={}, type_map={})
    assert type(result).__name__ == 'dict'

def test_replace_types_13_any_type_edge_type():
    result = replace_types(type_={'x': 1}, type_map={})
    assert type(result).__name__ == 'dict'

def test_replace_types_14_any_type_edge_type():
    result = replace_types(type_={'items': []}, type_map={})
    assert type(result).__name__ == 'dict'

def test_replace_types_15_nothing_none_type_map():
    result = replace_types(type_=None, type_map=None)
    assert type(result).__name__ == 'NoneType'

def test_replace_types_16_type_map():
    result = replace_types(type_=None, type_map={'key': 'value'})
    assert type(result).__name__ == 'NoneType'

def test_replace_types_17_mapping_edge_type_map():
    result = replace_types(type_=None, type_map={'x': 1})
    assert type(result).__name__ == 'NoneType'

def test_replace_types_18_mapping_edge_type_map():
    result = replace_types(type_=None, type_map={'items': []})
    assert type(result).__name__ == 'NoneType'

def test_replace_types_19_mapping_edge_type_map():
    result = replace_types(type_=None, type_map={'items': {}})
    assert type(result).__name__ == 'NoneType'

def test_replace_types_20_mapping_edge_type_map():
    result = replace_types(type_=None, type_map={'data': 1})
    assert type(result).__name__ == 'NoneType'
