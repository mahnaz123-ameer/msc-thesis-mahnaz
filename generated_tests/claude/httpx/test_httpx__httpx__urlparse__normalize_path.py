import pytest

from httpx._urlparse import normalize_path


def test_docstring_example():
    assert normalize_path("/path/./to/somewhere/..") == "/path/to"


def test_no_dots_unchanged():
    assert normalize_path("/a/b/c") == "/a/b/c"


def test_empty_path():
    assert normalize_path("") == ""


def test_root():
    assert normalize_path("/") == "/"


def test_dots_inside_names_unchanged():
    assert normalize_path("/file.txt") == "/file.txt"
    assert normalize_path("/a.b/c..d/...") == "/a.b/c..d/..."


def test_single_dot_removed():
    assert normalize_path("/a/./b") == "/a/b"


def test_double_dot_pops():
    assert normalize_path("/a/b/../c") == "/a/c"


def test_double_dot_beyond_root():
    assert normalize_path("/../a") == "/a"
    assert normalize_path("/../../a") == "/a"


def test_trailing_double_dot():
    assert normalize_path("/a/b/..") == "/a"


def test_trailing_dot():
    assert normalize_path("/a/b/.") == "/a/b"


def test_only_dot_segments():
    assert normalize_path("/./") == "/"
    assert normalize_path("/../") == "/"


def test_relative_path():
    assert normalize_path("a/./b/../c") == "a/c"


def test_relative_leading_double_dot():
    assert normalize_path("../a") == "a"


def test_bare_dot():
    assert normalize_path(".") == ""


def test_bare_double_dot():
    assert normalize_path("..") == ""


def test_rfc3986_examples():
    assert normalize_path("/a/b/c/./../../g") == "/a/g"
    assert normalize_path("mid/content=5/../6") == "mid/6"


def test_multiple_slashes_preserved():
    assert normalize_path("/a//./b") == "/a//b"


def test_non_string_raises():
    with pytest.raises(TypeError):
        normalize_path(None)
