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
