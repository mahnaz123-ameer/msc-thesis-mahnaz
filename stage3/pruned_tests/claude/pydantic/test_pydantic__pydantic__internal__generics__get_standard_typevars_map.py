from typing import Dict, Generic, List, Tuple, TypeVar

import pytest

from pydantic._internal._generics import get_standard_typevars_map

T = TypeVar('T')
K = TypeVar('K')
V = TypeVar('V')


class Box(Generic[T]):
    pass


class Pair(Generic[K, V]):
    pass


def test_non_generic_class_returns_none():
    assert get_standard_typevars_map(int) is None


def test_plain_object_returns_none():
    assert get_standard_typevars_map(42) is None
    assert get_standard_typevars_map(None) is None
    assert get_standard_typevars_map('str') is None


def test_unparametrized_generic_returns_none():
    assert get_standard_typevars_map(Box) is None


def test_single_typevar_parametrized():
    assert get_standard_typevars_map(Box[int]) == {T: int}


def test_two_typevars_parametrized():
    assert get_standard_typevars_map(Pair[str, float]) == {K: str, V: float}


def test_parametrized_with_typevar():
    assert get_standard_typevars_map(Box[K]) == {T: K}


def test_nested_parametrization():
    assert get_standard_typevars_map(Box[List[int]]) == {T: List[int]}


def test_typing_list_origin_has_no_parameters():
    # list has no __parameters__, so None is expected
    assert get_standard_typevars_map(List[int]) is None


def test_builtin_generic_alias_returns_none():
    assert get_standard_typevars_map(list[int]) is None
    assert get_standard_typevars_map(dict[str, int]) is None


def test_typing_dict_returns_none():
    assert get_standard_typevars_map(Dict[str, int]) is None


def test_result_is_dict():
    result = get_standard_typevars_map(Pair[int, int])
    assert isinstance(result, dict)
    assert list(result.keys()) == [K, V]


def test_partial_generic_subclass():
    class Sub(Pair[int, T]):
        pass

    assert get_standard_typevars_map(Sub[str]) == {T: str}
