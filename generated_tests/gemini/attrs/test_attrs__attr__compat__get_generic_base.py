import sys
import typing
import pytest

from attr._compat import get_generic_base


def test_normal_generic_alias():
    """Test that a generic alias returns its origin class."""
    MyClass = typing.Generic[typing.TypeVar("T")]
    generic_instance = MyClass[str]
    
    base = get_generic_base(generic_instance)
    assert base is MyClass


def test_normal_generic_alias_with_multiple_args():
    """Test a generic alias with multiple type arguments."""
    DictGeneric = typing.Mapping[str, int]
    
    base = get_generic_base(DictGeneric)
    assert base is typing.Mapping


def test_non_generic_class():
    """Test that a standard, non-generic class returns None."""
    class RegularClass:
        pass

    assert get_generic_base(RegularClass) is None


def test_standard_types():
    """Test standard built-in types return None."""
    assert get_generic_base(int) is None
    assert get_generic_base(str) is None
    assert get_generic_base(list) is None


def test_generic_class_definition_itself():
    """Test that the generic class definition itself (not an instantiation with parameters) returns None."""
    class MyGeneric(typing.Generic[typing.TypeVar("T")]):
        pass

    # A generic class definition is usually a type, but its __class__ is not _GenericAlias
    assert get_generic_base(MyGeneric) is None


def test_instances_of_classes():
    """Test that an instance of a class (rather than the class/alias itself) returns None."""
    class RegularClass:
        pass

    instance = RegularClass()
    assert get_generic_base(instance) is None


@pytest.mark.skipif(
    sys.version_info < (3, 9),
    reason="types.GenericAlias introduced in Python 3.9"
)
def test_types_generic_alias():
    """Test Python 3.9+ built-in generic types (e.g., list[int])."""
    builtin_generic = list[int]
    
    base = get_generic_base(builtin_generic)
    assert base is list


def test_edge_case_none():
    """Test passing None as input."""
    assert get_generic_base(None) is None


def test_edge_case_primitives():
    """Test passing primitive values as input."""
    assert get_generic_base(42) is None
    assert get_generic_base("hello") is None
