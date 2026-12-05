import io
import pytest
from httpx._utils import peek_filelike_length


def test_peek_filelike_length_bytes_io():
    buf = io.BytesIO(b"123456")
    buf.seek(2)
    assert peek_filelike_length(buf) == 6
    assert buf.tell() == 2


def test_peek_filelike_length_temp_file(tmp_path):
    p = tmp_path / "data.bin"
    p.write_bytes(b"abcdefghi")
    with p.open("rb") as f:
        assert peek_filelike_length(f) == 9


def test_peek_filelike_length_non_seekable_returns_none():
    class NonSeekable:
        pass

    assert peek_filelike_length(NonSeekable()) is None


def test_peek_filelike_length_empty_bytes_io():
    buf = io.BytesIO(b"")
    assert peek_filelike_length(buf) == 0
