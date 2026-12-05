import pytest
from rich._inspect import get_object_types_mro_as_strings


class DummyClass:
    pass


class ChildClass(DummyClass):
    pass


def test_mro_for_class():
    result = get_object_types_mro_as_strings(ChildClass)
    # The MRO should contain ChildClass, DummyClass, and object (or similar)
    assert isinstance(result, list)
    assert len(result) >= 3
    # Check that the first element corresponds to ChildClass
    assert result[0].endswith("ChildClass")
    assert "DummyClass" in result[1]
    assert "object" in result[-1]


def test_mro_for_instance():
    instance = ChildClass()
    result = get_object_types_mro_as_strings(instance)
    # Should behave the same as passing the class directly
    assert result[0].endswith("ChildClass")
    assert "DummyClass" in result[1]
    assert "object" in result[-1]


def test_mro_for_builtins():
    # Built-in type like int
    result = get_object_types_mro_as_strings(42)
    assert "builtins.int" in result
    assert "builtins.object" in result


def test_mro_for_builtin_class():
    result = get_object_types_mro_as_strings(str)
    assert "builtins.str" in result
    assert "builtins.object" in result


def test_mro_edge_case_object():
    # Passing the root object class itself
    result = get_object_types_mro_as_strings(object)
    assert result == ["builtins.object"]
