from typing import List, Optional, Union

import pytest
from fastapi._compat.shared import is_bytes_or_nonable_bytes_annotation


def test_bytes():
    assert is_bytes_or_nonable_bytes_annotation(bytes) is True


def test_bytes_subclass():
    class MyBytes(bytes):
        pass

    assert is_bytes_or_nonable_bytes_annotation(MyBytes) is True


def test_optional_bytes():
    assert is_bytes_or_nonable_bytes_annotation(Optional[bytes]) is True


def test_union_bytes_none():
    assert is_bytes_or_nonable_bytes_annotation(Union[bytes, None]) is True


def test_pep604_union():
    assert is_bytes_or_nonable_bytes_annotation(bytes | None) is True


def test_pep604_none_first():
    assert is_bytes_or_nonable_bytes_annotation(None | bytes) is True


def test_union_str_bytes():
    assert is_bytes_or_nonable_bytes_annotation(Union[str, bytes]) is True


def test_str():
    assert is_bytes_or_nonable_bytes_annotation(str) is False


def test_int():
    assert is_bytes_or_nonable_bytes_annotation(int) is False


def test_bytearray_not_bytes():
    assert is_bytes_or_nonable_bytes_annotation(bytearray) is False


def test_optional_str():
    assert is_bytes_or_nonable_bytes_annotation(Optional[str]) is False


def test_list_of_bytes():
    assert is_bytes_or_nonable_bytes_annotation(List[bytes]) is False


def test_builtin_list_of_bytes():
    assert is_bytes_or_nonable_bytes_annotation(list[bytes]) is False


def test_none():
    assert is_bytes_or_nonable_bytes_annotation(None) is False


def test_bytes_instance_not_type():
    assert is_bytes_or_nonable_bytes_annotation(b"abc") is False


def test_string_annotation():
    assert is_bytes_or_nonable_bytes_annotation("bytes") is False


def test_nested_optional_list_bytes():
    assert is_bytes_or_nonable_bytes_annotation(Optional[List[bytes]]) is False
