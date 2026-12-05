from typing import Annotated, Any, Generic, TypeVar, Union
import pytest
from pydantic._internal._generics import replace_types
from pydantic import BaseModel

T = TypeVar("T")
U = TypeVar("U")


class GenModel(BaseModel, Generic[T]):
    x: T


def test_replace_types_generics_and_unions():
    assert replace_types(list[T], {T: int}) == list[int]
    assert replace_types(tuple[T, list[T] | float], {T: str}) == tuple[str, list[str] | float]
    assert replace_types(Union[T, Any], {T: int}) is Any


def test_replace_types_annotated_and_list():
    ann = replace_types(Annotated[T, "meta"], {T: float})
    assert ann == Annotated[float, "meta"]
    assert replace_types([T, U], {T: int, U: str}) == [int, str]


def test_replace_types_pydantic_generic_model():
    replaced = replace_types(GenModel, {T: int})
    assert replaced is GenModel[int]


def test_replace_types_empty_map_and_no_match():
    assert replace_types(list[int], {}) == list[int]
    assert replace_types(list[int], None) == list[int]
    assert replace_types(str, {T: int}) is str
