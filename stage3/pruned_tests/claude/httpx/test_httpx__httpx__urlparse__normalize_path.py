import pytest

from httpx._urlparse import normalize_path




def test_no_dots_unchanged():
    assert normalize_path("/a/b/c") == "/a/b/c"






def test_dots_inside_names_unchanged():
    assert normalize_path("/file.txt") == "/file.txt"
    assert normalize_path("/a.b/c..d/...") == "/a.b/c..d/..."


def test_single_dot_removed():
    assert normalize_path("/a/./b") == "/a/b"


def test_double_dot_pops():
    assert normalize_path("/a/b/../c") == "/a/c"








def test_only_dot_segments():
    assert normalize_path("/./") == "/"
    assert normalize_path("/../") == "/"




def test_relative_leading_double_dot():
    assert normalize_path("../a") == "a"






def test_rfc3986_examples():
    assert normalize_path("/a/b/c/./../../g") == "/a/g"
    assert normalize_path("mid/content=5/../6") == "mid/6"




def test_non_string_raises():
    with pytest.raises(TypeError):
        normalize_path(None)
