from functools import cache
import pytest

from pydantic._internal._import_utils import import_cached_base_model
from pydantic import BaseModel


def test_import_cached_base_model_returns_base_model():
    """Test that the function returns the BaseModel class."""
    cls = import_cached_base_model()
    assert cls is BaseModel


def test_import_cached_base_model_is_cached():
    """Test that the function uses lru_cache (returns the exact same object reference)."""
    cls1 = import_cached_base_model()
    cls2 = import_cached_base_model()
    assert cls1 is cls2


def test_import_cached_base_model_cache_decorator_present():
    """Test that the function is decorated with @cache (or equivalent wrapped function)."""
    # Python's @cache wraps the function and typically exposes cache_info/cache_clear
    assert hasattr(import_cached_base_model, 'cache_info')
    assert hasattr(import_cached_base_model, 'cache_clear')


def test_import_cached_base_model_instantiation():
    """Test that the returned class can be used to define and instantiate a model."""
    Base = import_cached_base_model()

    class DynamicModel(Base):
        x: int

    instance = DynamicModel(x=42)
    assert instance.x == 42
