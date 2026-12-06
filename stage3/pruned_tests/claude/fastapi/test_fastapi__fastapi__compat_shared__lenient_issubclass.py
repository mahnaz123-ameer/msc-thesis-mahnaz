from typing import List

import pytest
from fastapi._compat.shared import lenient_issubclass


class Base:
    pass


class Child(Base):
    pass


def test_same_class():
    assert lenient_issubclass(int, int) is True


def test_subclass():
    assert lenient_issubclass(Child, Base) is True


def test_not_subclass():
    assert lenient_issubclass(Base, Child) is False


def test_bool_subclass_of_int():
    assert lenient_issubclass(bool, int) is True


def test_tuple_of_classes():
    assert lenient_issubclass(Child, (str, Base)) is True


def test_tuple_no_match():
    assert lenient_issubclass(Child, (str, int)) is False


def test_everything_subclass_of_object():
    assert lenient_issubclass(Child, object) is True


def test_instance_not_type_returns_false():
    assert lenient_issubclass(5, int) is False


def test_none_cls_returns_false():
    assert lenient_issubclass(None, object) is False


def test_string_cls_returns_false():
    assert lenient_issubclass("int", int) is False


def test_generic_alias_returns_false():
    assert lenient_issubclass(list[int], list) is False


def test_typing_generic_alias_returns_false():
    assert lenient_issubclass(List[int], list) is False


def test_empty_tuple():
    assert lenient_issubclass(int, ()) is False


def test_invalid_class_or_tuple_raises():
    with pytest.raises(TypeError):
        lenient_issubclass(int, 5)


def test_none_class_or_tuple_raises():
    with pytest.raises(TypeError):
        lenient_issubclass(int, None)
