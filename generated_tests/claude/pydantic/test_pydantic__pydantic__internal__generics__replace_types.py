import typing
from typing import Annotated, Any, Callable, Dict, List, Optional, Tuple, TypeVar, Union

import pytest

from pydantic._internal._generics import replace_types

T = TypeVar("T")
U = TypeVar("U")


def test_empty_type_map_returns_same_object():
    tp = List[T]
    assert replace_types(tp, {}) is tp


def test_none_type_map_returns_same_object():
    tp = Dict[T, U]
    assert replace_types(tp, None) is tp


def test_bare_typevar_is_replaced():
    assert replace_types(T, {T: int}) is int


def test_bare_typevar_not_in_map_is_unchanged():
    assert replace_types(U, {T: int}) is U


def test_plain_class_not_in_map_is_unchanged():
    assert replace_types(int, {T: str}) is int


def test_typing_list_replaced():
    assert replace_types(List[T], {T: int}) == List[int]


def test_builtin_list_generic_replaced():
    assert replace_types(list[T], {T: int}) == list[int]


def test_dict_with_two_typevars():
    assert replace_types(Dict[T, U], {T: str, U: int}) == Dict[str, int]


def test_partial_replacement_keeps_other_typevar():
    assert replace_types(dict[T, U], {T: str}) == dict[str, U]


def test_nested_generics():
    assert replace_types(List[Dict[str, T]], {T: float}) == List[Dict[str, float]]


def test_docstring_example_with_concrete_key():
    result = replace_types(tuple[str, list[str] | float], {str: int})
    assert result == tuple[int, list[int] | float]


def test_no_change_returns_identical_object():
    tp = List[int]
    assert replace_types(tp, {T: str}) is tp


def test_tuple_variadic():
    assert replace_types(Tuple[T, ...], {T: int}) == Tuple[int, ...]


def test_optional_replaced():
    assert replace_types(Optional[T], {T: int}) == Optional[int]


def test_union_replaced():
    assert replace_types(Union[T, str], {T: int}) == Union[int, str]


def test_pep604_union_replaced():
    result = replace_types(T | None, {T: int})
    assert result == (int | None)


def test_union_with_any_collapses_to_any():
    assert replace_types(Union[T, str], {T: Any}) is Any


def test_union_with_noreturn_is_dropped():
    result = replace_types(Union[T, str], {T: typing.NoReturn})
    assert result is str


def test_annotated_inner_type_replaced_and_metadata_kept():
    result = replace_types(Annotated[T, "meta"], {T: int})
    assert result == Annotated[int, "meta"]
    assert typing.get_args(result) == (int, "meta")


def test_annotated_with_nested_generic():
    result = replace_types(Annotated[List[T], "x", 1], {T: str})
    assert typing.get_args(result) == (List[str], "x", 1)


def test_callable_argument_list_replaced():
    result = replace_types(Callable[[T, int], U], {T: str, U: bool})
    assert result == Callable[[str, int], bool]


def test_list_argument_directly():
    assert replace_types([T, int], {T: str}) == [str, int]


def test_list_argument_unchanged_returns_same_list():
    lst = [int, str]
    assert replace_types(lst, {T: float}) is lst


def test_typevar_replaced_by_generic():
    assert replace_types(List[T], {T: Dict[str, int]}) == List[Dict[str, int]]


def test_non_type_value_returned_as_is():
    assert replace_types(42, {T: int}) == 42


def test_type_of_typevar():
    assert replace_types(type[T], {T: int}) == type[int]


def test_unhashable_input_without_args_raises():
    with pytest.raises(TypeError):
        replace_types({"a": 1}, {T: int})
