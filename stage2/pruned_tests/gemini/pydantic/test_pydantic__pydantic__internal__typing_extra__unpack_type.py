from typing import Any, List, Union
from typing_extensions import Unpack
import pytest

from pydantic._internal._typing_extra import unpack_type


def test_unpack_type_with_unpack() -> None:
    # Normal case: a type wrapped in Unpack
    tp = Unpack[int]
    assert unpack_type(tp) is int


def test_unpack_type_with_complex_unpack() -> None:
    # Normal case: unpacking a tuple or complex type
    tp = Unpack[tuple[int, str]]
    assert unpack_type(tp) == tuple[int, str]


def test_unpack_type_without_unpack() -> None:
    # Edge case: regular types that are not Unpack
    assert unpack_type(int) is None
    assert unpack_type(str) is None
    assert unpack_type(List[int]) is None
    assert unpack_type(Union[int, str]) is None


def test_unpack_type_with_none() -> None:
    # Edge case: passing None as the type
    assert unpack_type(None) is None  # type: ignore[arg-type]


def test_unpack_type_with_invalid_origin() -> None:
    # Edge case: types that have generic-like structures but are not Unpack
    assert unpack_type(list[int]) is None
