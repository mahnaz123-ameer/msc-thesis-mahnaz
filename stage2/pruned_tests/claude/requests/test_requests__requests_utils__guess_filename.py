import io

import pytest
from requests.utils import guess_filename


class Named:
    def __init__(self, name):
        self.name = name


def test_simple_name():
    assert guess_filename(Named("file.txt")) == "file.txt"


def test_path_returns_basename():
    assert guess_filename(Named("/some/dir/file.txt")) == "file.txt"


def test_relative_path():
    assert guess_filename(Named("dir/sub/data.csv")) == "data.csv"


def test_bytes_name():
    assert guess_filename(Named(b"/tmp/file.bin")) == b"file.bin"


def test_no_name_attribute():
    assert guess_filename(object()) is None


def test_none_object():
    assert guess_filename(None) is None


def test_name_none():
    assert guess_filename(Named(None)) is None


def test_empty_name():
    assert guess_filename(Named("")) is None


def test_angle_bracket_name_rejected():
    assert guess_filename(Named("<stdin>")) is None


def test_starts_with_angle_bracket():
    assert guess_filename(Named("<foo")) is None


def test_ends_with_angle_bracket():
    assert guess_filename(Named("foo>")) is None


def test_non_string_name():
    assert guess_filename(Named(123)) is None


def test_stringio_has_no_name():
    assert guess_filename(io.StringIO("data")) is None


def test_real_file_object(tmp_path):
    p = tmp_path / "upload.txt"
    p.write_text("x")
    with open(p) as fh:
        assert guess_filename(fh) == "upload.txt"


def test_trailing_slash_gives_empty():
    assert guess_filename(Named("dir/")) == ""
