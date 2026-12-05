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


def test_without_trailing_newline():
    pytest.importorskip("tokenize_rt")
    assert put_trailing_semicolon_back("x", True) == "x;"


def test_call_expression():
    pytest.importorskip("tokenize_rt")
    assert put_trailing_semicolon_back("plt.plot(x)\n", True) == "plt.plot(x);\n"


def test_comment_after_code():
    pytest.importorskip("tokenize_rt")
    out = put_trailing_semicolon_back("x = 1  # comment\n", True)
    assert out == "x = 1;  # comment\n"


def test_multiple_lines_only_last_gets_semicolon():
    pytest.importorskip("tokenize_rt")
    out = put_trailing_semicolon_back("a = 1\nb = 2\n", True)
    assert out == "a = 1\nb = 2;\n"


def test_trailing_blank_lines():
    pytest.importorskip("tokenize_rt")
    out = put_trailing_semicolon_back("x\n\n\n", True)
    assert out == "x;\n\n\n"


def test_multiline_call():
    pytest.importorskip("tokenize_rt")
    out = put_trailing_semicolon_back("f(\n    1,\n)\n", True)
    assert out == "f(\n    1,\n);\n"


def test_string_last_token():
    pytest.importorskip("tokenize_rt")
    out = put_trailing_semicolon_back("'foo'\n", True)
    assert out == "'foo';\n"


def test_returns_str():
    pytest.importorskip("tokenize_rt")
    assert isinstance(put_trailing_semicolon_back("x\n", True), str)
