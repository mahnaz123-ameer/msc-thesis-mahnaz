from attr.validators import or_
import json
import pytest


def test_or_01_normal_example():
    result = or_()
    assert type(result).__name__ == '_OrValidator'

def test_or_02_one_value_validators():
    result = or_('hello')
    assert type(result).__name__ == '_OrValidator'

def test_or_03_two_values_validators():
    result = or_('hello', 'world')
    assert type(result).__name__ == '_OrValidator'

def test_or_04_single_element_validators():
    result = or_(1)
    assert type(result).__name__ == '_OrValidator'

def test_or_05_duplicate_elements_validators():
    result = or_(1, 1)
    assert type(result).__name__ == '_OrValidator'

def test_or_additional_06_edge_collection_validators():
    result = or_(2)
    assert type(result).__name__ == '_OrValidator'

def test_or_additional_07_edge_collection_validators():
    result = or_('x')
    assert type(result).__name__ == '_OrValidator'

def test_or_additional_08_edge_collection_validators():
    result = or_('x', 'y')
    assert type(result).__name__ == '_OrValidator'

def test_or_additional_09_edge_collection_validators():
    result = or_(0)
    assert type(result).__name__ == '_OrValidator'

def test_or_additional_10_edge_collection_validators():
    result = or_('missing')
    assert type(result).__name__ == '_OrValidator'
