from typing import Optional, Sequence, Union
import pytest
from fastapi._compat.shared import is_bytes_sequence_annotation


def test_is_bytes_sequence_annotation_true():
    assert is_bytes_sequence_annotation(list[bytes]) is True
    assert is_bytes_sequence_annotation(Sequence[bytes]) is True
    assert is_bytes_sequence_annotation(list[Optional[bytes]]) is True
    assert is_bytes_sequence_annotation(Optional[list[bytes]]) is True
    assert is_bytes_sequence_annotation(Union[list[bytes], None]) is True


def test_is_bytes_sequence_annotation_false():
    assert is_bytes_sequence_annotation(bytes) is False
    assert is_bytes_sequence_annotation(list[str]) is False
    assert is_bytes_sequence_annotation(list[Union[int, str]]) is False
    assert is_bytes_sequence_annotation(int) is False
