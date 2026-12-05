from pydantic._internal._repr import display_as_type
import pytest


def test_display_as_type_01_baseline_example():
    result = display_as_type(obj='foobar')
    assert type(result).__name__ == 'str'

def test_display_as_type_02_any_type_edge_obj():
    result = display_as_type(obj=None)
    assert type(result).__name__ == 'str'

def test_display_as_type_03_any_type_edge_obj():
    result = display_as_type(obj='')
    assert type(result).__name__ == 'str'

def test_display_as_type_04_any_type_edge_obj():
    result = display_as_type(obj=0)
    assert type(result).__name__ == 'str'

def test_display_as_type_05_any_type_edge_obj():
    result = display_as_type(obj=1)
    assert type(result).__name__ == 'str'

def test_display_as_type_06_any_type_edge_obj():
    result = display_as_type(obj=-1)
    assert type(result).__name__ == 'str'

def test_display_as_type_07_any_type_edge_obj():
    result = display_as_type(obj=0.5)
    assert type(result).__name__ == 'str'

def test_display_as_type_08_any_type_edge_obj():
    result = display_as_type(obj='x')
    assert type(result).__name__ == 'str'

def test_display_as_type_09_any_type_edge_obj():
    result = display_as_type(obj='1')
    assert type(result).__name__ == 'str'

def test_display_as_type_10_any_type_edge_obj():
    result = display_as_type(obj=[])
    assert type(result).__name__ == 'str'

def test_display_as_type_11_any_type_edge_obj():
    result = display_as_type(obj=[1])
    assert type(result).__name__ == 'str'

def test_display_as_type_12_any_type_edge_obj():
    result = display_as_type(obj=[1, 2])
    assert type(result).__name__ == 'str'

def test_display_as_type_13_any_type_edge_obj():
    result = display_as_type(obj={})
    assert type(result).__name__ == 'str'

def test_display_as_type_14_any_type_edge_obj():
    result = display_as_type(obj={'x': 1})
    assert type(result).__name__ == 'str'

def test_display_as_type_15_any_type_edge_obj():
    result = display_as_type(obj={'items': []})
    assert type(result).__name__ == 'str'
