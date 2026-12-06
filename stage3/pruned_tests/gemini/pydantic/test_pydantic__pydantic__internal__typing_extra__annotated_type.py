from typing import Annotated, Any, List, Union
import pytest

from pydantic._internal._typing_extra import annotated_type


def test_annotated_type_normal():
    # Standard Annotated type
    assert annotated_type(Annotated[int, "metadata"]) == int
    assert annotated_type(Annotated[str, 123, 456]) == str
    assert annotated_type(Annotated[List[int], "meta"]) == List[int]


def test_annotated_type_nested():
    # Annotated wrapping another Annotated
    Inner = Annotated[int, "inner"]
    Outer = Annotated[Inner, "outer"]
    # get_origin(Outer) is Annotated, so it returns its __origin__, which is Inner
    assert annotated_type(Outer) == Inner


def test_annotated_type_non_annotated():
    # Regular types should return None
    assert annotated_type(int) is None
    assert annotated_type(str) is None
    assert annotated_type(List[int]) is None
    assert annotated_type(Union[int, str]) is None


def test_annotated_type_edge_cases():
    # None and other non-type objects
    assert annotated_type(None) is None  # type: ignore
    assert annotated_type(123) is None  # type: ignore
    assert annotated_type("not a type") is None  # type: ignore
