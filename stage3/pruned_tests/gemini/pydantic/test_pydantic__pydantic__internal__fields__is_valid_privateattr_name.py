import pytest
from pydantic._internal._fields import is_valid_privateattr_name


def test_valid_privateattr_name():
    # Normal case: single leading underscore with letters/numbers
    assert is_valid_privateattr_name('_private') is True
    assert is_valid_privateattr_name('_field1') is True
    assert is_valid_privateattr_name('_a') is True


def test_double_underscore_invalid():
    # Edge case: dunder names start with __ and should be invalid
    assert is_valid_privateattr_name('__private__') is False
    assert is_valid_privateattr_name('__init__') is False
    assert is_valid_privateattr_name('__') is False




def test_single_underscore_only():
    # Edge case: exactly one underscore
    assert is_valid_privateattr_name('_') is True
