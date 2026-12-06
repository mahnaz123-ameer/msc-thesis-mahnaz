import dataclasses
from collections import deque
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple, Union

import pytest
from pydantic import BaseModel

from fastapi import UploadFile
from fastapi._compat.shared import field_annotation_is_scalar


class Item(BaseModel):
    name: str


@dataclasses.dataclass
class Point:
    x: int
    y: int


@pytest.mark.parametrize("annotation", [int, str, float, bool, bytes, type(None)])
def test_builtin_scalars(annotation):
    assert field_annotation_is_scalar(annotation) is True


def test_ellipsis_is_scalar():
    assert field_annotation_is_scalar(Ellipsis) is True


def test_none_is_scalar():
    assert field_annotation_is_scalar(None) is True


def test_any_is_scalar():
    assert field_annotation_is_scalar(Any) is True


def test_optional_scalar():
    assert field_annotation_is_scalar(Optional[int]) is True


def test_union_of_scalars():
    assert field_annotation_is_scalar(Union[int, str]) is True


@pytest.mark.parametrize(
    "annotation",
    [list, set, tuple, frozenset, deque, List[int], list[str], Set[int], Tuple[int, ...], Sequence[int]],
)
def test_sequences_are_not_scalar(annotation):
    assert field_annotation_is_scalar(annotation) is False


@pytest.mark.parametrize("annotation", [dict, Dict[str, int], dict[str, Any]])
def test_mappings_are_not_scalar(annotation):
    assert field_annotation_is_scalar(annotation) is False


def test_pydantic_model_is_not_scalar():
    assert field_annotation_is_scalar(Item) is False


def test_dataclass_is_not_scalar():
    assert field_annotation_is_scalar(Point) is False


def test_upload_file_is_not_scalar():
    assert field_annotation_is_scalar(UploadFile) is False


def test_union_with_complex_member_is_not_scalar():
    assert field_annotation_is_scalar(Union[int, List[int]]) is False


def test_optional_model_is_not_scalar():
    assert field_annotation_is_scalar(Optional[Item]) is False


def test_pep604_union_with_list():
    assert field_annotation_is_scalar(int | list[int]) is False


def test_pep604_union_of_scalars():
    assert field_annotation_is_scalar(int | None) is True


def test_returns_bool():
    assert isinstance(field_annotation_is_scalar(int), bool)
    assert isinstance(field_annotation_is_scalar(list), bool)
