from typing import List, Optional, Union

import pytest
from fastapi import UploadFile
from fastapi._compat.shared import is_uploadfile_or_nonable_uploadfile_annotation


def test_uploadfile():
    assert is_uploadfile_or_nonable_uploadfile_annotation(UploadFile) is True


def test_uploadfile_subclass():
    class MyUpload(UploadFile):
        pass

    assert is_uploadfile_or_nonable_uploadfile_annotation(MyUpload) is True


def test_starlette_uploadfile():
    from starlette.datastructures import UploadFile as StarletteUploadFile

    assert is_uploadfile_or_nonable_uploadfile_annotation(StarletteUploadFile) is True


def test_optional_uploadfile():
    assert is_uploadfile_or_nonable_uploadfile_annotation(Optional[UploadFile]) is True


def test_union_uploadfile_none():
    assert is_uploadfile_or_nonable_uploadfile_annotation(Union[UploadFile, None]) is True


def test_pep604_union():
    assert is_uploadfile_or_nonable_uploadfile_annotation(UploadFile | None) is True


def test_union_with_str():
    assert is_uploadfile_or_nonable_uploadfile_annotation(Union[str, UploadFile]) is True


def test_bytes():
    assert is_uploadfile_or_nonable_uploadfile_annotation(bytes) is False


def test_str():
    assert is_uploadfile_or_nonable_uploadfile_annotation(str) is False


def test_optional_str():
    assert is_uploadfile_or_nonable_uploadfile_annotation(Optional[str]) is False


def test_list_of_uploadfile():
    assert is_uploadfile_or_nonable_uploadfile_annotation(List[UploadFile]) is False


def test_builtin_list_of_uploadfile():
    assert is_uploadfile_or_nonable_uploadfile_annotation(list[UploadFile]) is False


def test_none():
    assert is_uploadfile_or_nonable_uploadfile_annotation(None) is False


def test_string_annotation():
    assert is_uploadfile_or_nonable_uploadfile_annotation("UploadFile") is False


def test_arbitrary_object():
    assert is_uploadfile_or_nonable_uploadfile_annotation(object()) is False
