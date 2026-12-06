from typing import Annotated, ClassVar, ForwardRef
import pytest
from pydantic._internal._typing_extra import is_classvar_annotation


def test_is_classvar_annotation_true_cases():
    assert is_classvar_annotation(ClassVar) is True
    assert is_classvar_annotation(ClassVar[int]) is True
    assert is_classvar_annotation(Annotated[ClassVar[int], "meta"]) is True
    assert is_classvar_annotation("ClassVar[int]") is True
    assert is_classvar_annotation(ForwardRef("ClassVar[str]")) is True


def test_is_classvar_annotation_false_cases():
    assert is_classvar_annotation(int) is False
    assert is_classvar_annotation(list[int]) is False
    assert is_classvar_annotation(Annotated[int, "meta"]) is False
    assert is_classvar_annotation("int") is False
    assert is_classvar_annotation(None) is False
