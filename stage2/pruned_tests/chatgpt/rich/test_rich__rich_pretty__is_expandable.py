from rich.pretty import is_expandable
import json
import pytest


def test_is_expandable_01_normal_example():
    result = is_expandable(obj=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_expandable_02_empty_value_obj():
    result = is_expandable(obj='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_expandable_03_zero_value_obj():
    result = is_expandable(obj=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_expandable_additional_04_edge_value_obj():
    result = is_expandable(obj=1)
    assert type(result).__name__ == 'bool'

def test_is_expandable_additional_05_edge_value_obj():
    result = is_expandable(obj=[])
    assert type(result).__name__ == 'bool'

def test_is_expandable_additional_06_edge_value_obj():
    result = is_expandable(obj={})
    assert type(result).__name__ == 'bool'

def test_is_expandable_edge_07():
    result = is_expandable(obj=-1)
    assert type(result).__name__ == 'bool'


def test_is_expandable_edge_08():
    result = is_expandable(obj=1.5)
    assert type(result).__name__ == 'bool'


def test_is_expandable_edge_09():
    result = is_expandable(obj=True)
    assert type(result).__name__ == 'bool'


def test_is_expandable_edge_10():
    result = is_expandable(obj=False)
    assert type(result).__name__ == 'bool'
