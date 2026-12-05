from typing import Optional, Sequence, Union
import pytest
from fastapi import UploadFile
from fastapi._compat.shared import is_uploadfile_sequence_annotation


def test_is_uploadfile_sequence_annotation_true():
    assert is_uploadfile_sequence_annotation(list[UploadFile]) is True
    assert is_uploadfile_sequence_annotation(Sequence[UploadFile]) is True
    assert is_uploadfile_sequence_annotation(list[Optional[UploadFile]]) is True
    assert is_uploadfile_sequence_annotation(Optional[list[UploadFile]]) is True
    assert is_uploadfile_sequence_annotation(Union[list[UploadFile], None]) is True


def test_is_uploadfile_sequence_annotation_false():
    assert is_uploadfile_sequence_annotation(UploadFile) is False
    assert is_uploadfile_sequence_annotation(list[bytes]) is False
    assert is_uploadfile_sequence_annotation(list[Union[int, str]]) is False
    assert is_uploadfile_sequence_annotation(str) is False
