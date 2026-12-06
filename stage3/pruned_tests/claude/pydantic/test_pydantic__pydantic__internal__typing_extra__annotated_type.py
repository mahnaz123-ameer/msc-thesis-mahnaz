import typing
from typing import Annotated

import pytest

from pydantic._internal._typing_extra import annotated_type


def test_simple_annotated():
    assert annotated_type(Annotated[int, "meta"]) is int


def test_annotated_with_generic():
    assert annotated_type(Annotated[list[int], "meta"]) == list[int]


def test_annotated_with_multiple_metadata():
    assert annotated_type(Annotated[str, 1, 2, 3]) is str


def test_nested_annotated_is_flattened():
    assert annotated_type(Annotated[Annotated[int, "a"], "b"]) is int


def test_plain_type_returns_none():
    assert annotated_type(int) is None


def test_generic_alias_returns_none():
    assert annotated_type(list[int]) is None


def test_optional_of_annotated_returns_none():
    assert annotated_type(typing.Optional[Annotated[int, "x"]]) is None


def test_none_returns_none():
    assert annotated_type(None) is None


def test_arbitrary_object_returns_none():
    assert annotated_type(object()) is None


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        annotated_type()
