from typing import Annotated, Optional, Sequence, Union
import pytest
from fastapi._compat.shared import field_annotation_is_scalar_sequence


def test_field_annotation_is_scalar_sequence_true():
    assert field_annotation_is_scalar_sequence(list[int]) is True
    assert field_annotation_is_scalar_sequence(tuple[str, ...]) is True
    assert field_annotation_is_scalar_sequence(Sequence[float]) is True
    assert field_annotation_is_scalar_sequence(Optional[list[int]]) is True
    assert field_annotation_is_scalar_sequence(Annotated[list[str], "meta"]) is True


def test_field_annotation_is_scalar_sequence_false():
    assert field_annotation_is_scalar_sequence(int) is False
    assert field_annotation_is_scalar_sequence(list[dict[str, int]]) is False
    assert field_annotation_is_scalar_sequence(Union[list[int], dict[str, int]]) is False
    assert field_annotation_is_scalar_sequence(Optional[int]) is False
