import typing
from typing import Annotated, ClassVar, ForwardRef, List, Optional

import pytest

from pydantic._internal._typing_extra import is_classvar_annotation


def test_bare_classvar():
    assert is_classvar_annotation(ClassVar) is True


def test_parametrized_classvar():
    assert is_classvar_annotation(ClassVar[int]) is True


def test_classvar_with_generic():
    assert is_classvar_annotation(ClassVar[List[int]]) is True


def test_annotated_classvar():
    assert is_classvar_annotation(Annotated[ClassVar[int], "meta"]) is True


def test_plain_int_is_not_classvar():
    assert is_classvar_annotation(int) is False


def test_list_is_not_classvar():
    assert is_classvar_annotation(List[int]) is False


def test_optional_is_not_classvar():
    assert is_classvar_annotation(Optional[int]) is False


def test_annotated_non_classvar():
    assert is_classvar_annotation(Annotated[int, "meta"]) is False


def test_string_classvar():
    assert is_classvar_annotation("ClassVar[int]") is True


def test_string_typing_classvar():
    assert is_classvar_annotation("typing.ClassVar[int]") is True


def test_string_bare_classvar():
    assert is_classvar_annotation("ClassVar") is True


def test_string_non_classvar():
    assert is_classvar_annotation("int") is False


def test_string_containing_classvar_not_at_start():
    assert is_classvar_annotation("List[ClassVar[int]]") is False


def test_forward_ref_classvar():
    assert is_classvar_annotation(ForwardRef("ClassVar[int]")) is True


def test_forward_ref_non_classvar():
    assert is_classvar_annotation(ForwardRef("int")) is False


def test_empty_string():
    assert is_classvar_annotation("") is False


def test_none():
    assert is_classvar_annotation(None) is False


def test_arbitrary_object():
    assert is_classvar_annotation(object()) is False


def test_number():
    assert is_classvar_annotation(123) is False


def test_similar_name_string():
    assert is_classvar_annotation("ClassVariable") is False
