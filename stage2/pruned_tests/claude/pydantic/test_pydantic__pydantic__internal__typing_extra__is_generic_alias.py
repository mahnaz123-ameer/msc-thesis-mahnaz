import collections.abc
import typing

import pytest

from pydantic._internal._typing_extra import is_generic_alias

T = typing.TypeVar("T")


class MyGeneric(typing.Generic[T]):
    pass


def test_builtin_list_alias():
    assert is_generic_alias(list[int]) is True


def test_builtin_dict_alias():
    assert is_generic_alias(dict[str, int]) is True


def test_typing_list_alias():
    assert is_generic_alias(typing.List[int]) is True


def test_typing_dict_alias():
    assert is_generic_alias(typing.Dict[str, int]) is True


def test_abc_alias():
    assert is_generic_alias(collections.abc.Sequence[int]) is True


def test_user_generic_alias():
    assert is_generic_alias(MyGeneric[int]) is True


def test_plain_builtin_class_is_false():
    assert is_generic_alias(list) is False


def test_plain_user_generic_class_is_false():
    assert is_generic_alias(MyGeneric) is False


def test_int_is_false():
    assert is_generic_alias(int) is False


def test_none_is_false():
    assert is_generic_alias(None) is False


def test_instance_is_false():
    assert is_generic_alias([1, 2, 3]) is False


def test_typevar_is_false():
    assert is_generic_alias(T) is False


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        is_generic_alias()
