import collections
import typing

import pytest

from pydantic._internal._typing_extra import is_namedtuple

Point = collections.namedtuple("Point", ["x", "y"])


class Person(typing.NamedTuple):
    name: str
    age: int


def test_collections_namedtuple_is_true():
    assert is_namedtuple(Point) is True


def test_typing_namedtuple_is_true():
    assert is_namedtuple(Person) is True


def test_subclass_of_namedtuple_is_true():
    class Point3(Point):
        pass

    assert is_namedtuple(Point3) is True


def test_empty_namedtuple_is_true():
    Empty = collections.namedtuple("Empty", [])
    assert is_namedtuple(Empty) is True


def test_plain_tuple_is_false():
    assert is_namedtuple(tuple) is False


def test_tuple_subclass_without_fields_is_false():
    class MyTuple(tuple):
        pass

    assert is_namedtuple(MyTuple) is False


def test_tuple_subclass_with_fields_attr_is_true():
    class Fake(tuple):
        _fields = ("a",)

    assert is_namedtuple(Fake) is True


def test_non_tuple_class_with_fields_is_false():
    class NotTuple:
        _fields = ("a",)

    assert is_namedtuple(NotTuple) is False


def test_namedtuple_instance_is_false():
    assert is_namedtuple(Point(1, 2)) is False


def test_generic_tuple_alias_is_false():
    assert is_namedtuple(tuple[int, str]) is False


@pytest.mark.parametrize("value", [None, 1, "Point", list, dict])
def test_other_values_are_false(value):
    assert is_namedtuple(value) is False


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        is_namedtuple()
