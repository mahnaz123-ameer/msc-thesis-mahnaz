from pydantic._internal._utils import lenient_issubclass
import json
import pytest


def test_lenient_issubclass_01_normal_example():
    result = lenient_issubclass(cls=None, class_or_tuple=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_02_empty_value_cls():
    result = lenient_issubclass(cls='', class_or_tuple=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_03_zero_value_cls():
    result = lenient_issubclass(cls=0, class_or_tuple=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_04_empty_value_class_or_tuple():
    result = lenient_issubclass(cls=None, class_or_tuple='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_05_zero_value_class_or_tuple():
    result = lenient_issubclass(cls=None, class_or_tuple=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_06_combined_boundary_inputs():
    result = lenient_issubclass(cls='', class_or_tuple=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_07_combined_boundary_inputs():
    result = lenient_issubclass(cls=0, class_or_tuple=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_lenient_issubclass_additional_08_edge_value_cls():
    result = lenient_issubclass(cls=1, class_or_tuple=None)
    assert type(result).__name__ == 'bool'

def test_lenient_issubclass_additional_09_edge_value_cls():
    result = lenient_issubclass(cls=[], class_or_tuple=None)
    assert type(result).__name__ == 'bool'

def test_lenient_issubclass_additional_10_edge_value_cls():
    result = lenient_issubclass(cls={}, class_or_tuple=None)
    assert type(result).__name__ == 'bool'
