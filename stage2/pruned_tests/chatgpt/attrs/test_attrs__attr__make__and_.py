from attr._make import and_
import json
import pytest


def test_and_01_normal_example():
    result = and_()
    assert type(result).__name__ == '_AndValidator'

def test_and_02_one_value_validators():
    result = and_('hello')
    assert type(result).__name__ == '_AndValidator'

def test_and_03_two_values_validators():
    result = and_('hello', 'world')
    assert type(result).__name__ == '_AndValidator'

def test_and_04_single_element_validators():
    result = and_(1)
    assert type(result).__name__ == '_AndValidator'

def test_and_05_duplicate_elements_validators():
    result = and_(1, 1)
    assert type(result).__name__ == '_AndValidator'

def test_and_additional_06_edge_collection_validators():
    result = and_(2)
    assert type(result).__name__ == '_AndValidator'

def test_and_additional_07_edge_collection_validators():
    result = and_('x')
    assert type(result).__name__ == '_AndValidator'

def test_and_additional_08_edge_collection_validators():
    result = and_('x', 'y')
    assert type(result).__name__ == '_AndValidator'

def test_and_additional_09_edge_collection_validators():
    result = and_(0)
    assert type(result).__name__ == '_AndValidator'

def test_and_additional_10_edge_collection_validators():
    result = and_('missing')
    assert type(result).__name__ == '_AndValidator'
