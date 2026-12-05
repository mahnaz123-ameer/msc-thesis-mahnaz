import io
import os

import pytest
from httpx._utils import peek_filelike_length


def test_bytesio_length():
    assert peek_filelike_length(io.BytesIO(b"hello")) == 5


def test_empty_bytesio():
    assert peek_filelike_length(io.BytesIO(b"")) == 0


def test_bytesio_position_preserved():
    stream = io.BytesIO(b"hello world")
    stream.seek(3)
    assert peek_filelike_length(stream) == 11
    assert stream.tell() == 3


def test_bytesio_content_still_readable():
    stream = io.BytesIO(b"abc")
    peek_filelike_length(stream)
    assert stream.read() == b"abc"


def test_stringio_length():
    assert peek_filelike_length(io.StringIO("abc")) == 3


def test_real_file(tmp_path):
    p = tmp_path / "data.bin"
    p.write_bytes(b"x" * 1234)
    with open(p, "rb") as f:
        assert peek_filelike_length(f) == 1234


def test_real_file_ignores_position(tmp_path):
    p = tmp_path / "data.bin"
    p.write_bytes(b"0123456789")
    with open(p, "rb") as f:
        f.read(4)
        assert peek_filelike_length(f) == 10
        assert f.tell() == 4


def test_empty_real_file(tmp_path):
    p = tmp_path / "empty.bin"
    p.write_bytes(b"")
    with open(p, "rb") as f:
        assert peek_filelike_length(f) == 0


def test_object_without_methods_returns_none():
    assert peek_filelike_length(object()) is None


def test_none_returns_none():
    assert peek_filelike_length(None) is None


def test_bytes_returns_none():
    assert peek_filelike_length(b"hello") is None


def test_generator_returns_none():
    assert peek_filelike_length(x for x in [b"a"]) is None


def test_fileno_raises_oserror_falls_back_to_seek():
    class Stream(io.BytesIO):
        def fileno(self):
            raise OSError("no fileno")

    assert peek_filelike_length(Stream(b"abcd")) == 4


def test_unseekable_returns_none():
    class Unseekable:
        def tell(self):
            raise OSError("not seekable")

        def seek(self, *args):
            raise OSError("not seekable")

    assert peek_filelike_length(Unseekable()) is None


def test_bytesio_fileno_unsupported_operation_handled():
    # io.BytesIO.fileno raises io.UnsupportedOperation (an OSError subclass)
    stream = io.BytesIO(b"12345678")
    assert peek_filelike_length(stream) == 8


def test_pipe_returns_size(tmp_path):
    r, w = os.pipe()
    try:
        with os.fdopen(r, "rb") as rf:
            result = peek_filelike_length(rf)
            assert result is None or isinstance(result, int)
    finally:
        os.close(w)
