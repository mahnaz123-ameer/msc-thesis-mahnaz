from typing import Dict, Generic, List, TypeVar
import pytest
from pydantic._internal._generics import iter_contained_typevars
from pydantic import BaseModel

T = TypeVar("T")
U = TypeVar("U")


class GenericModel(BaseModel, Generic[T]):
    x: T


class Box(BaseModel):
    pass


def test_iter_contained_typevars_direct_and_nested():
    assert list(iter_contained_typevars(T)) == [T]
    assert list(iter_contained_typevars(list[T])) == [T]
    assert list(iter_contained_typevars(dict[T, list[U]])) == [T, U]
    assert list(iter_contained_typevars(GenericModel)) == [T]


def test_iter_contained_typevars_list_and_dict_values():
    assert list(iter_contained_typevars([T, U])) == [T, U]
    d = {"a": T, "b": list[U]}
    assert list(iter_contained_typevars(d.values())) == [T, U]


def test_iter_contained_typevars_no_typevars():
    assert list(iter_contained_typevars(int)) == []
    assert list(iter_contained_typevars(list[int])) == []
    assert list(iter_contained_typevars(Box)) == []
