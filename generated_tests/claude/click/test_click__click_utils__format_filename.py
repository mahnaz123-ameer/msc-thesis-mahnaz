import os
import pathlib
import pytest
from click.utils import format_filename


def test_plain_str():
    assert format_filename("foo.txt") == "foo.txt"


def test_full_path_unchanged():
    assert format_filename("/a/b/c.txt") == "/a/b/c.txt"


def test_shorten_strips_directory():
    assert format_filename("/a/b/c.txt", shorten=True) == "c.txt"


def test_shorten_with_no_directory():
    assert format_filename("c.txt", shorten=True) == "c.txt"


def test_shorten_trailing_slash_gives_empty():
    assert format_filename("/a/b/", shorten=True) == ""


def test_bytes_filename():
    assert format_filename(b"foo.txt") == "foo.txt"


def test_bytes_shorten():
    assert format_filename(b"/x/y/z.bin", shorten=True) == "z.bin"


def test_pathlib_path():
    p = pathlib.PurePosixPath("dir") / "file.py"
    assert format_filename(p) == os.fspath(p)


def test_pathlib_shorten():
    p = pathlib.Path("dir") / "file.py"
    assert format_filename(p, shorten=True) == "file.py"


def test_unicode_preserved():
    assert format_filename("héllo_ü.txt") == "héllo_ü.txt"


def test_surrogate_escape_replaced():
    name = b"bad\xff.txt".decode("utf-8", "surrogateescape")
    result = format_filename(name)
    assert result == "bad�.txt"
    result.encode("utf-8")  # must not raise


def test_invalid_bytes_replaced():
    result = format_filename(b"bad\xff.txt")
    assert "bad" in result
    assert result.endswith(".txt")
    result.encode("utf-8")


def test_empty_string():
    assert format_filename("") == ""


def test_returns_str():
    assert isinstance(format_filename(b"abc"), str)


def test_none_raises():
    with pytest.raises(TypeError):
        format_filename(None)


def test_int_raises():
    with pytest.raises(TypeError):
        format_filename(123)
