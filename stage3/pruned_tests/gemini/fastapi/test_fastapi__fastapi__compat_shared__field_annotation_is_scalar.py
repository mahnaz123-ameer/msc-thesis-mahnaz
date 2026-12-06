from typing import Any, Dict, List, Optional, Union
import pytest

from fastapi._compat.shared import field_annotation_is_scalar


def test_scalar_ellipsis():
    assert field_annotation_is_scalar(Ellipsis) is True


def test_scalar_primitive_types():
    assert field_annotation_is_scalar(int) is True
    assert field_annotation_is_scalar(str) is True
    assert field_annotation_is_scalar(float) is True
    assert field_annotation_is_scalar(bool) is True
    assert field_annotation_is_scalar(bytes) is True


def test_complex_types():
    assert field_annotation_is_scalar(List[int]) is False
    assert field_annotation_is_scalar(Dict[str, Any]) is False
    assert field_annotation_is_scalar(set) is False
    assert field_annotation_is_scalar(tuple) is False


def test_optional_and_union_types():
    # Depending on how field_annotation_is_complex treats Optional/Union,
    # usually Unions are considered complex.
    assert field_annotation_is_scalar(Optional[int]) is False
    assert field_annotation_is_scalar(Union[int, str]) is False


def test_edge_cases():
    # None as an annotation (or type None)
    assert field_annotation_is_scalar(None) is True
    assert field_annotation_is_scalar(type(None)) is True
