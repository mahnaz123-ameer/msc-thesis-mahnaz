from attr.filters import include
import json
import pytest


def test_include_01_normal_example():
    result = include()
    assert type(result).__name__ == 'function'

def test_include_02_one_value_what():
    result = include('hello')
    assert type(result).__name__ == 'function'

def test_include_03_two_values_what():
    result = include('hello', 'world')
    assert type(result).__name__ == 'function'

def test_include_04_single_element_what():
    result = include(1)
    assert type(result).__name__ == 'function'

def test_include_05_duplicate_elements_what():
    result = include(1, 1)
    assert type(result).__name__ == 'function'





