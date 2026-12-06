import typing

import pytest

from pydantic._internal._generics import get_origin


class FakePydanticGeneric:
    __pydantic_generic_metadata__ = {"origin": dict, "args": (int,), "parameters": ()}


def test_builtin_generic_alias():
    assert get_origin(list[int]) is list


def test_typing_list_alias():
    assert get_origin(typing.List[int]) is list


def test_typing_dict_alias():
    assert get_origin(typing.Dict[str, int]) is dict


def test_union_origin():
    assert get_origin(typing.Union[int, str]) is typing.Union


def test_plain_class_returns_none():
    assert get_origin(int) is None


def test_none_returns_none():
    assert get_origin(None) is None


def test_pydantic_generic_metadata_is_used():
    assert get_origin(FakePydanticGeneric) is dict


def test_metadata_without_origin_key_returns_none():
    class NoOrigin:
        __pydantic_generic_metadata__ = {"args": (int,)}

    assert get_origin(NoOrigin) is None


def test_empty_metadata_falls_back_to_typing():
    class EmptyMeta:
        __pydantic_generic_metadata__ = {}

    assert get_origin(EmptyMeta) is None


def test_arbitrary_object_returns_none():
    assert get_origin(object()) is None


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_origin()
