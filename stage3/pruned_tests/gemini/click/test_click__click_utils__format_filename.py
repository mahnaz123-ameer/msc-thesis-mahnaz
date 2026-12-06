import pathlib
import pytest
from click.utils import format_filename


def test_format_filename_str_and_pathlike():
    assert format_filename("/tmp/dir/file.txt") == "/tmp/dir/file.txt"
    assert format_filename(pathlib.PurePosixPath("/tmp/dir/file.txt")) == "/tmp/dir/file.txt"


def test_format_filename_shorten():
    assert format_filename("/a/b/c/file.txt", shorten=True) == "file.txt"
    assert format_filename(b"/a/b/file.txt", shorten=True) == "file.txt"


def test_format_filename_bytes_and_invalid_utf8():
    assert format_filename(b"hello.txt") == "hello.txt"
    res = format_filename(b"bad\xffname.txt")
    assert "\ufffd" in res


def test_format_filename_surrogate_escape_in_str():
    res = format_filename("bad\udcffname.txt")
    assert res == "bad\ufffdname.txt"


def test_format_filename_invalid_type():
    with pytest.raises(TypeError):
        format_filename(123)
