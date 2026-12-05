import warnings
from typing import Dict, List, Optional, Set, Tuple, Union

import pytest

from fastapi._compat.shared import annotation_is_pydantic_v1

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    try:
        from pydantic import v1 as pydantic_v1
    except Exception:  # pragma: no cover
        pydantic_v1 = None

from pydantic import BaseModel


needs_v1 = pytest.mark.skipif(pydantic_v1 is None, reason="pydantic.v1 not available")

if pydantic_v1 is not None:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")

        class V1Model(pydantic_v1.BaseModel):
            x: int
else:  # pragma: no cover
    V1Model = None


class V2Model(BaseModel):
    x: int


@needs_v1
def test_v1_model_class_is_true():
    assert annotation_is_pydantic_v1(V1Model) is True


@needs_v1
def test_optional_v1_model_is_true():
    assert annotation_is_pydantic_v1(Optional[V1Model]) is True


@needs_v1
def test_union_with_v1_model_is_true():
    assert annotation_is_pydantic_v1(Union[int, V1Model]) is True


@needs_v1
def test_pep604_union_with_v1_model_is_true():
    assert annotation_is_pydantic_v1(V1Model | None) is True


@needs_v1
def test_list_of_v1_model_is_true():
    assert annotation_is_pydantic_v1(List[V1Model]) is True
    assert annotation_is_pydantic_v1(list[V1Model]) is True


@needs_v1
def test_nested_sequence_of_v1_model_is_true():
    assert annotation_is_pydantic_v1(List[List[V1Model]]) is True


@needs_v1
def test_set_and_tuple_of_v1_model():
    assert annotation_is_pydantic_v1(Set[V1Model]) is True
    assert annotation_is_pydantic_v1(Tuple[V1Model, ...]) is True


@needs_v1
def test_v1_model_instance_is_false():
    assert annotation_is_pydantic_v1(V1Model(x=1)) is False


def test_v2_model_is_false():
    assert annotation_is_pydantic_v1(V2Model) is False


def test_list_of_v2_model_is_false():
    assert annotation_is_pydantic_v1(List[V2Model]) is False


@pytest.mark.parametrize("ann", [int, str, bytes, float, bool, type(None), None])
def test_scalar_types_are_false(ann):
    assert annotation_is_pydantic_v1(ann) is False


def test_plain_list_and_union_of_scalars_false():
    assert annotation_is_pydantic_v1(List[int]) is False
    assert annotation_is_pydantic_v1(Union[int, str]) is False
    assert annotation_is_pydantic_v1(Optional[int]) is False


@needs_v1
def test_dict_of_v1_model_is_false():
    # Dict is not a sequence, so values aren't inspected
    assert annotation_is_pydantic_v1(Dict[str, V1Model]) is False


def test_arbitrary_objects_false():
    assert annotation_is_pydantic_v1("not a type") is False
    assert annotation_is_pydantic_v1(42) is False
    assert annotation_is_pydantic_v1(object) is False
