from attr.filters import exclude
import json
import pytest


def test_exclude_01_normal_example():
    result = exclude()
    assert type(result).__name__ == 'function'

def test_exclude_02_one_value_what():
    result = exclude('hello')
    assert type(result).__name__ == 'function'

def test_exclude_03_two_values_what():
    result = exclude('hello', 'world')
    assert type(result).__name__ == 'function'

def test_exclude_04_single_element_what():
    result = exclude(1)
    assert type(result).__name__ == 'function'

def test_exclude_05_duplicate_elements_what():
    result = exclude(1, 1)
    assert type(result).__name__ == 'function'

def test_exclude_additional_06_edge_collection_what():
    result = exclude(2)
    assert type(result).__name__ == 'function'

def test_exclude_additional_07_edge_collection_what():
    result = exclude('x')
    assert type(result).__name__ == 'function'

def test_exclude_additional_08_edge_collection_what():
    result = exclude('x', 'y')
    assert type(result).__name__ == 'function'

def test_exclude_additional_09_edge_collection_what():
    result = exclude(0)
    assert type(result).__name__ == 'function'

def test_exclude_additional_10_edge_collection_what():
    result = exclude('missing')
    assert type(result).__name__ == 'function'
