from typing import Optional, Union
import pytest
from fastapi import UploadFile
from fastapi._compat.shared import is_uploadfile_or_nonable_uploadfile_annotation


def test_is_uploadfile_direct():
    assert is_uploadfile_or_nonable_uploadfile_annotation(UploadFile) is True


def test_is_uploadfile_subclass():
    class CustomUploadFile(UploadFile):
        pass

    assert is_uploadfile_or_nonable_uploadfile_annotation(CustomUploadFile) is True


def test_is_uploadfile_optional_and_union():
    assert is_uploadfile_or_nonable_uploadfile_annotation(Optional[UploadFile]) is True
    assert is_uploadfile_or_nonable_uploadfile_annotation(UploadFile | None) is True
    assert is_uploadfile_or_nonable_uploadfile_annotation(Union[UploadFile, str]) is True


def test_is_uploadfile_other_types():
    assert is_uploadfile_or_nonable_uploadfile_annotation(bytes) is False
    assert is_uploadfile_or_nonable_uploadfile_annotation(Optional[str]) is False
    assert is_uploadfile_or_nonable_uploadfile_annotation(None) is False
