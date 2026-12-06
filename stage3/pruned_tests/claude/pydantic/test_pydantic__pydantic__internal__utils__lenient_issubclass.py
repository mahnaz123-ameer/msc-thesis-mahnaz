from typing import Dict, List, Union
import collections.abc

import pytest

from pydantic._internal._utils import lenient_issubclass


class Base:
    pass


class Child(Base):
    pass


def test_subclass_true():
    assert lenient_issubclass(Child, Base) is True


def test_same_class_true():
    assert lenient_issubclass(Base, Base) is True


def test_not_subclass_false():
    assert lenient_issubclass(Base, Child) is False
    assert lenient_issubclass(int, str) is False


def test_tuple_of_classes():
    assert lenient_issubclass(Child, (int, Base)) is True
    assert lenient_issubclass(Child, (int, str)) is False


def test_bool_subclass_of_int():
    assert lenient_issubclass(bool, int) is True


def test_object_base():
    assert lenient_issubclass(Child, object) is True


def test_instance_returns_false():
    assert lenient_issubclass(Child(), Base) is False
    assert lenient_issubclass(5, int) is False


def test_none_returns_false():
    assert lenient_issubclass(None, object) is False


def test_generic_alias_returns_false():
    assert lenient_issubclass(List[int], list) is False


def test_builtin_generic_alias_returns_false():
    assert lenient_issubclass(list[int], list) is False


def test_abc():
    assert lenient_issubclass(list, collections.abc.Sequence) is True
    assert lenient_issubclass(int, collections.abc.Sequence) is False


def test_invalid_second_argument_raises():
    with pytest.raises(TypeError):
        lenient_issubclass(int, 5)


def test_empty_tuple():
    assert lenient_issubclass(int, ()) is False
