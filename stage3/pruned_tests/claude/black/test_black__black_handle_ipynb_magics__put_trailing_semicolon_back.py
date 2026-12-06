import pytest

from black.handle_ipynb_magics import put_trailing_semicolon_back


def test_no_semicolon_returns_src_unchanged():
    src = "x = 1\n"
    assert put_trailing_semicolon_back(src, False) is src


def test_no_semicolon_any_src():
    assert put_trailing_semicolon_back("anything ( invalid", False) == "anything ( invalid"


def test_simple_expression():
    pytest.importorskip("tokenize_rt")
    assert put_trailing_semicolon_back("x = 1\n", True) == "x = 1;\n"
















def test_returns_str():
    pytest.importorskip("tokenize_rt")
    assert isinstance(put_trailing_semicolon_back("x\n", True), str)
