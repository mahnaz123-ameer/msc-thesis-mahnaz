from typing import Callable, Dict, Generic, List, Optional, Tuple, TypeVar, Union

import pytest

from pydantic._internal._generics import iter_contained_typevars

T = TypeVar('T')
U = TypeVar('U')
V = TypeVar('V')


def test_typevar_itself():
    assert list(iter_contained_typevars(T)) == [T]


def test_concrete_type_has_no_typevars():
    assert list(iter_contained_typevars(int)) == []


def test_none_has_no_typevars():
    assert list(iter_contained_typevars(None)) == []


def test_list_of_typevar():
    assert list(iter_contained_typevars(List[T])) == [T]


def test_dict_of_typevars():
    assert list(iter_contained_typevars(Dict[T, U])) == [T, U]


def test_nested_generics():
    assert list(iter_contained_typevars(Dict[T, List[Tuple[U, V]]])) == [T, U, V]


def test_duplicates_are_yielded():
    assert list(iter_contained_typevars(Dict[T, T])) == [T, T]


def test_union_with_typevar():
    result = list(iter_contained_typevars(Union[T, int]))
    assert result == [T]


def test_optional_typevar():
    assert list(iter_contained_typevars(Optional[T])) == [T]


def test_python_list_of_types():
    assert list(iter_contained_typevars([T, int, List[U]])) == [T, U]


def test_empty_list():
    assert list(iter_contained_typevars([])) == []


def test_dict_values():
    d = {'a': T, 'b': List[U]}
    assert list(iter_contained_typevars(d.values())) == [T, U]


def test_callable_typevars():
    result = list(iter_contained_typevars(Callable[[T], U]))
    assert result == [T, U]


def test_builtin_generic_alias():
    assert list(iter_contained_typevars(list[T])) == [T]


def test_user_generic_class_parametrized():
    class Box(Generic[T]):
        pass

    assert list(iter_contained_typevars(Box[U])) == [U]
    assert list(iter_contained_typevars(Box[int])) == []


def test_is_generator():
    gen = iter_contained_typevars(T)
    assert hasattr(gen, '__next__')


def test_tuple_not_traversed_as_container():
    # plain tuples are not list/DictValues, get_args returns () for them
    assert list(iter_contained_typevars((T, U))) == []


def test_string_has_no_typevars():
    assert list(iter_contained_typevars('T')) == []
