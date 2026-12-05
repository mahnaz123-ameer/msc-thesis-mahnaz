from collections import namedtuple
from typing import NamedTuple, Tuple, Union
import pytest

from pydantic._internal._typing_extra import is_namedtuple


class StandardNamedTuple(NamedTuple):
    a: int
    b: str


def test_standard_namedtuple():
    assert is_namedtuple(StandardNamedTuple) is True


def test_collections_namedtuple():
    ColNamedTuple = namedtuple('ColNamedTuple', ['x', 'y'])
    assert is_namedtuple(ColNamedTuple) is True


def test_regular_tuple():
    assert is_namedtuple(tuple) is False
    assert is_namedtuple(Tuple[int, int]) is False
    assert is_namedtuple(tuple()) is False


def test_subclass_of_tuple_without_fields():
    class CustomTuple(tuple):
        pass

    assert is_namedtuple(CustomTuple) is False


def test_tuple_with_fake_fields():
    class FakeNamedTuple(tuple):
        _fields = ('a', 'b')

    # Even though it has _fields, if it's a subclass of tuple and defines _fields, 
    # the current implementation checks lenient_issubclass(tp, tuple) and hasattr(tp, '_fields').
    # Let's verify what the implementation actually does:
    assert is_namedtuple(FakeNamedTuple) is True


def test_parametrized_namedtuple():
    # Parametrized generic classes created via typing.NamedTuple
    class GenericNamedTuple(NamedTuple):
        x: int

    # Parametrized version (e.g., GenericNamedTuple[int]) usually loses _fields or is not a direct class in some Python versions,
    # or is treated as a GenericAlias. Let's test standard usage.
    # Note: GenericNamedTuple itself is a namedtuple class.
    assert is_namedtuple(GenericNamedTuple) is True


def test_non_type_inputs():
    assert is_namedtuple(123) is False
    assert is_namedtuple("not a type") is False
    assert is_namedtuple(None) is False


def test_other_classes():
    class RegularClass:
        _fields = ('a',)

    assert is_namedtuple(RegularClass) is False
    assert is_namedtuple(Union[int, str]) is False
