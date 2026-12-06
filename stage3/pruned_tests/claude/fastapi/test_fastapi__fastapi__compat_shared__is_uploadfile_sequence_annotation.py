from typing import Annotated, List, Optional, Set, Tuple, Union

import pytest

from fastapi import UploadFile
from fastapi._compat.shared import is_uploadfile_sequence_annotation


@pytest.mark.parametrize("ann", [List[UploadFile], list[UploadFile], Set[UploadFile], Tuple[UploadFile, ...]])
def test_uploadfile_sequences_true(ann):
    assert is_uploadfile_sequence_annotation(ann) is True


def test_list_of_optional_uploadfile_true():
    assert is_uploadfile_sequence_annotation(List[Optional[UploadFile]]) is True


def test_subclass_of_uploadfile_true():
    class MyUpload(UploadFile):
        pass

    assert is_uploadfile_sequence_annotation(List[MyUpload]) is True


def test_bare_list_true():
    assert is_uploadfile_sequence_annotation(list) is True


def test_single_uploadfile_false():
    assert is_uploadfile_sequence_annotation(UploadFile) is False


def test_list_of_other_false():
    assert is_uploadfile_sequence_annotation(List[bytes]) is False
    assert is_uploadfile_sequence_annotation(List[str]) is False


def test_optional_list_true():
    assert is_uploadfile_sequence_annotation(Optional[List[UploadFile]]) is True


def test_pep604_union_true():
    assert is_uploadfile_sequence_annotation(list[UploadFile] | None) is True


def test_union_no_sequence_false():
    assert is_uploadfile_sequence_annotation(Union[UploadFile, None]) is False
    assert is_uploadfile_sequence_annotation(Union[int, str]) is False


def test_mixed_tuple_false():
    assert is_uploadfile_sequence_annotation(Tuple[UploadFile, int]) is False


def test_nested_false():
    assert is_uploadfile_sequence_annotation(List[List[UploadFile]]) is False


def test_annotated_list():
    assert is_uploadfile_sequence_annotation(Annotated[List[UploadFile], "m"]) is True


def test_non_type_false():
    assert is_uploadfile_sequence_annotation(None) is False
    assert is_uploadfile_sequence_annotation("x") is False
