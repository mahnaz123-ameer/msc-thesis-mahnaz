import typing
from typing import Annotated

import pytest

from pydantic._internal._typing_extra import is_annotated


def test_annotated_is_true():
    assert is_annotated(Annotated[int, "meta"]) is True


def test_annotated_with_ellipsis_metadata():
    assert is_annotated(Annotated[int, ...]) is True


def test_annotated_generic_is_true():
    assert is_annotated(Annotated[list[str], 1, 2]) is True


def test_plain_type_is_false():
    assert is_annotated(int) is False


def test_generic_alias_is_false():
    assert is_annotated(list[int]) is False


def test_union_is_false():
    assert is_annotated(typing.Union[int, str]) is False


def test_optional_annotated_is_false():
    assert is_annotated(typing.Optional[Annotated[int, "x"]]) is False


def test_none_is_false():
    assert is_annotated(None) is False


def test_string_is_false():
    assert is_annotated("Annotated[int, 1]") is False


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        is_annotated()
