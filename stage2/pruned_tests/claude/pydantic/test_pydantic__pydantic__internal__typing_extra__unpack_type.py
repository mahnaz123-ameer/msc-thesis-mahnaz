import sys
import typing

import pytest

from pydantic._internal._typing_extra import unpack_type

requires_unpack = pytest.mark.skipif(
    not hasattr(typing, "Unpack"), reason="typing.Unpack requires Python 3.11+"
)


class Movie(typing.TypedDict):
    name: str
    year: int


@requires_unpack
def test_unpack_tuple():
    assert unpack_type(typing.Unpack[tuple[int, str]]) == tuple[int, str]


@requires_unpack
def test_unpack_typed_dict():
    assert unpack_type(typing.Unpack[Movie]) is Movie


@requires_unpack
def test_unpack_typevartuple():
    Ts = typing.TypeVarTuple("Ts")
    assert unpack_type(typing.Unpack[Ts]) is Ts


def test_plain_type_returns_none():
    assert unpack_type(int) is None


def test_generic_alias_returns_none():
    assert unpack_type(list[int]) is None


def test_union_returns_none():
    assert unpack_type(typing.Union[int, str]) is None


def test_none_returns_none():
    assert unpack_type(None) is None


def test_arbitrary_object_returns_none():
    assert unpack_type("Unpack[int]") is None


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        unpack_type()
