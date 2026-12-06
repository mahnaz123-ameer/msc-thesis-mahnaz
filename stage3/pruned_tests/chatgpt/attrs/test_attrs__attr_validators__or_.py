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





