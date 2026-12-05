from typing import Optional, Union
import pytest
from fastapi._compat.shared import is_bytes_or_nonable_bytes_annotation


def test_is_bytes_or_nonable_bytes_direct():
    assert is_bytes_or_nonable_bytes_annotation(bytes) is True


def test_is_bytes_or_nonable_bytes_subclass():
    class MyBytes(bytes):
        pass

    assert is_bytes_or_nonable_bytes_annotation(MyBytes) is True


def test_is_bytes_or_nonable_bytes_optional_and_union():
    assert is_bytes_or_nonable_bytes_annotation(Optional[bytes]) is True
    assert is_bytes_or_nonable_bytes_annotation(bytes | None) is True
    assert is_bytes_or_nonable_bytes_annotation(Union[bytes, str]) is True


def test_is_bytes_or_nonable_bytes_non_bytes():
    assert is_bytes_or_nonable_bytes_annotation(str) is False
    assert is_bytes_or_nonable_bytes_annotation(int) is False
    assert is_bytes_or_nonable_bytes_annotation(Optional[str]) is False
    assert is_bytes_or_nonable_bytes_annotation(None) is False
