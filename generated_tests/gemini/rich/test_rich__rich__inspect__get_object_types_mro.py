from typing import Any
import pytest

from rich._inspect import get_object_types_mro


class CustomClass:
    pass


class SubClass(CustomClass):
    pass


def test_get_object_types_mro_with_class() -> None:
    """Test passing a class directly returns its MRO."""
    mro = get_object_types_mro(SubClass)
    assert mro == (SubClass, CustomClass, object)


def test_get_object_types_mro_with_instance() -> None:
    """Test passing an instance returns the MRO of its class."""
    instance = SubClass()
    mro = get_object_types_mro(instance)
    assert mro == (SubClass, CustomClass, object)


def test_get_object_types_mro_with_builtin_type() -> None:
    """Test passing a built-in type like int."""
    mro = get_object_types_mro(int)
    assert mro == (int, object)


def test_get_object_types_mro_with_builtin_instance() -> None:
    """Test passing an instance of a built-in type."""
    mro = get_object_types_mro(42)
    assert mro == (int, object)


def test_get_object_types_mro_with_object_without_mro_nor_standard_type() -> None:
    """Test edge cases where an object might lack standard attributes or have unusual behavior."""
    class DummyWithoutStandardAttributes:
        # Intentionally delete or mask __mro__ and type behavior if possible,
        # or test a plain object.
        pass

    obj = DummyWithoutStandardAttributes()
    mro = get_object_types_mro(obj)
    assert mro == (DummyWithoutStandardAttributes, object)
