import typing
from typing import Generic, TypeVar, List, Dict

import pytest

from attr._compat import get_generic_base


T = TypeVar("T")


class Box(Generic[T]):
    pass


class Pair(Generic[T]):
    pass


def test_returns_origin_for_parametrized_user_generic():
    assert get_generic_base(Box[int]) is Box


def test_returns_origin_for_different_type_argument():
    assert get_generic_base(Box[str]) is Box
    assert get_generic_base(Pair[float]) is Pair


def test_returns_origin_for_nested_generic_argument():
    assert get_generic_base(Box[List[int]]) is Box


def test_returns_origin_for_typevar_parametrization():
    assert get_generic_base(Box[T]) is Box


def test_returns_none_for_plain_generic_class():
    assert get_generic_base(Box) is None


def test_returns_none_for_regular_class():
    class Plain:
        pass

    assert get_generic_base(Plain) is None


def test_returns_none_for_builtin_types():
    assert get_generic_base(int) is None
    assert get_generic_base(str) is None
    assert get_generic_base(list) is None


def test_returns_none_for_builtin_generic_alias_pep585():
    # list[int] is a types.GenericAlias, not typing._GenericAlias
    assert get_generic_base(list[int]) is None


def test_typing_special_generic_alias_not_treated_as_generic_base():
    # typing.List (unparametrized) is a _SpecialGenericAlias, a different class
    assert get_generic_base(List) is None


def test_typing_parametrized_list_returns_origin():
    # typing.List[int] is a typing._GenericAlias whose origin is list
    assert get_generic_base(List[int]) is list
    assert get_generic_base(Dict[str, int]) is dict


@pytest.mark.parametrize("value", [None, 0, 1.5, "Box[int]", object(), [1, 2]])
def test_returns_none_for_non_type_values(value):
    assert get_generic_base(value) is None


def test_union_is_not_a_plain_generic_alias():
    result = get_generic_base(typing.Union[int, str])
    # Union aliases are a separate alias class (_UnionGenericAlias) on modern Pythons
    assert result is None or result is typing.Union


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_generic_base()
