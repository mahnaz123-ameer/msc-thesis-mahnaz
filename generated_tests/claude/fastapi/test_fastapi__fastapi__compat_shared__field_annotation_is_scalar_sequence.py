from typing import Annotated, Dict, FrozenSet, List, Optional, Sequence, Set, Tuple, Union

import pytest

from fastapi._compat.shared import field_annotation_is_scalar_sequence
from pydantic import BaseModel


class Model(BaseModel):
    a: int


@pytest.mark.parametrize(
    "ann",
    [List[int], list[str], Set[float], FrozenSet[bool], Tuple[int, ...], Sequence[str], List[bytes]],
)
def test_scalar_sequences_true(ann):
    assert field_annotation_is_scalar_sequence(ann) is True


def test_bare_list_true():
    assert field_annotation_is_scalar_sequence(list) is True


@pytest.mark.parametrize("ann", [int, str, bytes, float, bool])
def test_scalars_false(ann):
    assert field_annotation_is_scalar_sequence(ann) is False


def test_sequence_of_models_false():
    assert field_annotation_is_scalar_sequence(List[Model]) is False


def test_nested_sequence_false():
    assert field_annotation_is_scalar_sequence(List[List[int]]) is False


def test_dict_false():
    assert field_annotation_is_scalar_sequence(Dict[str, int]) is False
    assert field_annotation_is_scalar_sequence(dict) is False


def test_optional_list_true():
    assert field_annotation_is_scalar_sequence(Optional[List[int]]) is True


def test_union_list_and_scalar_true():
    assert field_annotation_is_scalar_sequence(Union[List[int], int]) is True


def test_union_of_scalars_only_false():
    assert field_annotation_is_scalar_sequence(Union[int, str]) is False


def test_union_with_model_false():
    assert field_annotation_is_scalar_sequence(Union[List[int], Model]) is False


def test_pep604_union():
    assert field_annotation_is_scalar_sequence(list[int] | None) is True
    assert field_annotation_is_scalar_sequence(int | None) is False


def test_annotated_unwrapped():
    assert field_annotation_is_scalar_sequence(Annotated[List[int], "x"]) is True
    assert field_annotation_is_scalar_sequence(Annotated[int, "x"]) is False


def test_model_false():
    assert field_annotation_is_scalar_sequence(Model) is False


def test_non_type_inputs_false():
    assert field_annotation_is_scalar_sequence(None) is False
    assert field_annotation_is_scalar_sequence(3) is False
