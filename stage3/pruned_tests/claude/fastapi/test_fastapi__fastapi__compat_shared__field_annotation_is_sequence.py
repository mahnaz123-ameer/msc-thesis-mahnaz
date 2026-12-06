from collections import deque
from typing import Annotated, Any, Dict, FrozenSet, List, Mapping, Optional, Sequence, Set, Tuple, Union

import pytest

from fastapi._compat.shared import field_annotation_is_sequence


@pytest.mark.parametrize(
    "ann",
    [list, set, frozenset, tuple, deque, List[int], list[int], Set[str], FrozenSet[int], Tuple[int, str], Sequence[int]],
)
def test_sequences_true(ann):
    assert field_annotation_is_sequence(ann) is True


@pytest.mark.parametrize("ann", [int, float, bool, type(None), Any])
def test_scalars_false(ann):
    assert field_annotation_is_sequence(ann) is False


def test_str_and_bytes_not_sequences():
    assert field_annotation_is_sequence(str) is False
    assert field_annotation_is_sequence(bytes) is False


def test_dict_and_mapping_false():
    assert field_annotation_is_sequence(dict) is False
    assert field_annotation_is_sequence(Dict[str, int]) is False
    assert field_annotation_is_sequence(Mapping[str, int]) is False


def test_optional_list_true():
    assert field_annotation_is_sequence(Optional[List[int]]) is True


def test_union_without_sequence_false():
    assert field_annotation_is_sequence(Union[int, str]) is False
    assert field_annotation_is_sequence(Optional[int]) is False


def test_pep604_union():
    assert field_annotation_is_sequence(list[int] | None) is True
    assert field_annotation_is_sequence(int | str) is False


def test_annotated():
    assert field_annotation_is_sequence(Annotated[List[int], "m"]) is True
    assert field_annotation_is_sequence(Annotated[int, "m"]) is False


def test_nested_annotated_in_union():
    assert field_annotation_is_sequence(Union[Annotated[List[int], "m"], None]) is True


def test_non_type_values_false():
    assert field_annotation_is_sequence(None) is False
    assert field_annotation_is_sequence([1, 2]) is False
    assert field_annotation_is_sequence("abc") is False
