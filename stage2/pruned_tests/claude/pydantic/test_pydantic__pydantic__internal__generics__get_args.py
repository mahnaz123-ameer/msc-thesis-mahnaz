import typing

import pytest

from pydantic._internal._generics import get_args


class FakePydanticGeneric:
    __pydantic_generic_metadata__ = {"origin": list, "args": (int, str), "parameters": ()}


def test_builtin_generic_alias():
    assert get_args(list[int]) == (int,)


def test_typing_dict_alias():
    assert get_args(typing.Dict[str, int]) == (str, int)


def test_union_args():
    assert set(get_args(typing.Union[int, str])) == {int, str}


def test_plain_class_has_no_args():
    assert get_args(int) == ()


def test_none_has_no_args():
    assert get_args(None) == ()


def test_pydantic_generic_metadata_is_used():
    assert get_args(FakePydanticGeneric) == (int, str)


def test_metadata_without_args_key_returns_none():
    class NoArgs:
        __pydantic_generic_metadata__ = {"origin": None}

    assert get_args(NoArgs) is None


def test_empty_metadata_falls_back_to_typing():
    class EmptyMeta:
        __pydantic_generic_metadata__ = {}

    assert get_args(EmptyMeta) == ()


def test_none_metadata_falls_back_to_typing():
    class NoneMeta:
        __pydantic_generic_metadata__ = None

    assert get_args(NoneMeta) == ()


def test_nested_generic():
    assert get_args(dict[str, list[int]]) == (str, list[int])


def test_arbitrary_object_has_no_args():
    assert get_args(object()) == ()


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_args()
