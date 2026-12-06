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





