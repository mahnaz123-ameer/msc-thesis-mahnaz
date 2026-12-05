import io
from types import SimpleNamespace
from unittest.mock import patch
import pytest

from requests.utils import super_len


def test_super_len_sequences_bytes_and_multibyte_str():
    assert super_len([1, 2, 3, 4]) == 4
    assert super_len(b"hello") == 5
    assert super_len("café") == len("café".encode("utf-8"))


def test_super_len_object_with_len_attribute():
    obj = SimpleNamespace(len=42)
    assert super_len(obj) == 42


def test_super_len_bytes_io_full_and_partially_read():
    stream = io.BytesIO(b"abcdef")
    assert super_len(stream) == 6

    stream.seek(2)
    assert super_len(stream) == 4
    assert stream.tell() == 2


def test_super_len_fileno_binary_and_text_mode_warning():
    binary_file = SimpleNamespace(fileno=lambda: 7, mode="rb")
    with (
        patch("requests.utils.os.fstat", return_value=SimpleNamespace(st_size=128)),
        pytest.warns(None) as record,
    ):
        assert super_len(binary_file) == 128
        assert len(record) == 0

    text_file = SimpleNamespace(fileno=lambda: 8, mode="r")
    with (
        patch("requests.utils.os.fstat", return_value=SimpleNamespace(st_size=64)),
        pytest.warns(UserWarning, match="binary size of the file"),
    ):
        assert super_len(text_file) == 64


def test_super_len_empty_stream_unseekable_and_oserror_edge_cases():
    assert super_len(b"") == 0
    assert super_len("") == 0
    assert super_len(object()) == 0

    unseekable = io.RawIOBase()
    assert super_len(unseekable) == 0

    broken_fileno = SimpleNamespace(fileno=lambda: 9, mode="rb")
    broken_tell_stream = SimpleNamespace(
        fileno=lambda: (_ for _ in ()).throw(io.UnsupportedOperation("no fileno")),
        tell=lambda: (_ for _ in ()).throw(OSError("pipe")),
    )
    assert super_len(broken_tell_stream) == 0

    with patch("requests.utils.os.fstat", return_value=SimpleNamespace(st_size=10)):
        assert super_len(broken_fileno) == 10


def test_super_len_invalid_inputs_raise_expected_exceptions():
    bad_len_obj = SimpleNamespace(__len__=lambda: -5)
    with pytest.raises(ValueError):
        super_len(bad_len_obj)
