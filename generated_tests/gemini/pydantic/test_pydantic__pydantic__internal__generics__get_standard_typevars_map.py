from typing import Generic, TypeVar
import pytest
from pydantic._internal._generics import get_standard_typevars_map

T = TypeVar("T")
U = TypeVar("U")


class Box(Generic[T, U]):
    pass


def test_get_standard_typevars_map_generic_class():
    mapping = get_standard_typevars_map(Box[int, str])
    assert mapping == {T: int, U: str}


def test_get_standard_typevars_map_non_generic_or_unparameterized():
    assert get_standard_typevars_map(int) is None
    assert get_standard_typevars_map(Box) is None
    assert get_standard_typevars_map(123) is None


def test_get_standard_typevars_map_builtin_list():
    res = get_standard_typevars_map(list[int])
    assert res is None or isinstance(res, dict)
