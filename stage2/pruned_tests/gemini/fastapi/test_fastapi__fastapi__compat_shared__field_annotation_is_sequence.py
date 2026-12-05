from typing import Annotated, Optional, Sequence, Union
import pytest
from fastapi._compat.shared import field_annotation_is_sequence


def test_field_annotation_is_sequence_true():
    assert field_annotation_is_sequence(list) is True
    assert field_annotation_is_sequence(list[int]) is True
    assert field_annotation_is_sequence(tuple[str, int]) is True
    assert field_annotation_is_sequence(set[int]) is True
    assert field_annotation_is_sequence(Sequence[int]) is True
    assert field_annotation_is_sequence(Optional[list[str]]) is True
    assert field_annotation_is_sequence(Annotated[list[int], "meta"]) is True


def test_field_annotation_is_sequence_false():
    assert field_annotation_is_sequence(int) is False
    assert field_annotation_is_sequence(str) is False
    assert field_annotation_is_sequence(dict[str, int]) is False
    assert field_annotation_is_sequence(Union[int, str]) is False
