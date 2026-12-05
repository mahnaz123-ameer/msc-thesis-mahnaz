import pytest

from pydantic._internal._fields import is_valid_field_name


def test_normal_field_names():
    assert is_valid_field_name('name') is True
    assert is_valid_field_name('age') is True
    assert is_valid_field_name('user_id') is True
    assert is_valid_field_name('Field123') is True


def test_invalid_field_names_starting_with_underscore():
    assert is_valid_field_name('_name') is False
    assert is_valid_field_name('__age') is False
    assert is_valid_field_name('_') is False
    assert is_valid_field_name('__private_field__') is False


def test_edge_cases():
    assert is_valid_field_name('') is True
    assert is_valid_field_name(' 123') is True
    assert is_valid_field_name(' 123'.strip()) is True
