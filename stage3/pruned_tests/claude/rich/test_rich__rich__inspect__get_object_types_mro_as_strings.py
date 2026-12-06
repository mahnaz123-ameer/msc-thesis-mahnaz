import json

import pytest

from rich._inspect import get_object_types_mro_as_strings


class Outer:
    class Inner:
        pass


class Base:
    pass


class Child(Base):
    pass


def test_stdlib_class():
    assert list(get_object_types_mro_as_strings(json.JSONDecoder)) == [
        "json.decoder.JSONDecoder",
        "builtins.object",
    ]


def test_stdlib_instance():
    assert list(get_object_types_mro_as_strings(json.JSONDecoder())) == [
        "json.decoder.JSONDecoder",
        "builtins.object",
    ]


def test_builtin_int():
    assert list(get_object_types_mro_as_strings(5)) == ["builtins.int", "builtins.object"]


def test_bool_class():
    assert list(get_object_types_mro_as_strings(bool)) == [
        "builtins.bool",
        "builtins.int",
        "builtins.object",
    ]


def test_object():
    assert list(get_object_types_mro_as_strings(object)) == ["builtins.object"]


def test_user_class_hierarchy():
    result = list(get_object_types_mro_as_strings(Child))
    assert result == [f"{__name__}.Child", f"{__name__}.Base", "builtins.object"]


def test_nested_class_uses_qualname():
    result = list(get_object_types_mro_as_strings(Outer.Inner()))
    assert result[0] == f"{__name__}.Outer.Inner"


def test_none_value():
    assert list(get_object_types_mro_as_strings(None)) == [
        "builtins.NoneType",
        "builtins.object",
    ]


def test_all_items_are_strings():
    assert all(isinstance(s, str) for s in get_object_types_mro_as_strings([1, 2]))


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_object_types_mro_as_strings()
