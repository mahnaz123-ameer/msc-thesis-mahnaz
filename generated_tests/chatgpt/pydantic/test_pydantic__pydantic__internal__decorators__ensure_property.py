from pydantic._internal._decorators import ensure_property
import json
import pytest


def test_ensure_property_01_normal_example():
    result = ensure_property(f=None)
    assert type(result).__name__ == 'property'

def test_ensure_property_02_empty_value_f():
    result = ensure_property(f='')
    assert type(result).__name__ == 'property'

def test_ensure_property_03_zero_value_f():
    result = ensure_property(f=0)
    assert type(result).__name__ == 'property'

def test_ensure_property_additional_04_edge_value_f():
    result = ensure_property(f=1)
    assert type(result).__name__ == 'property'

def test_ensure_property_additional_05_edge_value_f():
    result = ensure_property(f=[])
    assert type(result).__name__ == 'property'

def test_ensure_property_additional_06_edge_value_f():
    result = ensure_property(f={})
    assert type(result).__name__ == 'property'

def test_ensure_property_edge_07():
    result = ensure_property(f=-1)
    assert type(result).__name__ == 'property'


def test_ensure_property_edge_08():
    result = ensure_property(f=1.5)
    assert type(result).__name__ == 'property'


def test_ensure_property_edge_09():
    result = ensure_property(f=True)
    assert type(result).__name__ == 'property'


def test_ensure_property_edge_10():
    result = ensure_property(f=False)
    assert type(result).__name__ == 'property'
