from functools import cache
import pytest

from pydantic._internal._import_utils import import_cached_field_info
from pydantic.fields import FieldInfo


def test_import_cached_field_info_returns_field_info():
    """Test that the function successfully returns the FieldInfo class."""
    result = import_cached_field_info()
    assert result is FieldInfo


def test_import_cached_field_info_is_cached():
    """Test that the function is properly cached (returns the exact same object on multiple calls)."""
    first_call = import_cached_field_info()
    second_call = import_cached_field_info()
    
    assert first_call is second_call
    # Also verify it has the cache wrapper attribute as expected from functools.cache
    assert hasattr(import_cached_field_info, 'cache_parameters') or hasattr(import_cached_field_info, 'cache_info')


def test_import_cached_field_info_type():
    """Test that the returned object is a type and can be instantiated or used like FieldInfo."""
    cls = import_cached_field_info()
    assert isinstance(cls, type)
    
    # Verify we can instantiate FieldInfo using the returned class
    field_info = cls(default=42)
    assert field_info.default == 42
