from collections import deque
from dataclasses import dataclass
from typing import Annotated, Any, Dict, FrozenSet, List, Mapping, Optional, Sequence, Set, Tuple, Union

import pytest

from fastapi import UploadFile
from fastapi._compat.shared import field_annotation_is_complex
from pydantic import BaseModel


class Model(BaseModel):
    a: int


@dataclass
class DC:
    a: int


@pytest.mark.parametrize("ann", [int, str, float, bool, bytes, type(None)])
def test_scalars_not_complex(ann):
    assert field_annotation_is_complex(ann) is False


def test_basemodel_is_complex():
    assert field_annotation_is_complex(Model) is True


def test_dataclass_is_complex():
    assert field_annotation_is_complex(DC) is True


def test_dict_and_mapping_complex():
    assert field_annotation_is_complex(dict) is True
    assert field_annotation_is_complex(Dict[str, int]) is True
    assert field_annotation_is_complex(Mapping[str, int]) is True


@pytest.mark.parametrize(
    "ann", [list, List[int], list[int], Set[int], FrozenSet[int], Tuple[int, ...], Sequence[int], deque]
)
def test_sequences_complex(ann):
    assert field_annotation_is_complex(ann) is True


def test_uploadfile_complex():
    assert field_annotation_is_complex(UploadFile) is True


def test_optional_scalar_not_complex():
    assert field_annotation_is_complex(Optional[int]) is False


def test_optional_model_complex():
    assert field_annotation_is_complex(Optional[Model]) is True


def test_union_mixed_complex():
    assert field_annotation_is_complex(Union[int, List[int]]) is True
    assert field_annotation_is_complex(Union[int, str]) is False


def test_pep604_union():
    assert field_annotation_is_complex(int | None) is False
    assert field_annotation_is_complex(Model | None) is True


def test_annotated_unwrapped():
    assert field_annotation_is_complex(Annotated[int, "meta"]) is False
    assert field_annotation_is_complex(Annotated[List[int], "meta"]) is True
    assert field_annotation_is_complex(Annotated[Model, "meta"]) is True


def test_str_is_not_sequence_complex():
    assert field_annotation_is_complex(str) is False


def test_any_not_complex():
    assert field_annotation_is_complex(Any) is False


def test_non_type_values():
    assert field_annotation_is_complex(None) is False
    assert field_annotation_is_complex(5) is False
    assert field_annotation_is_complex("text") is False
