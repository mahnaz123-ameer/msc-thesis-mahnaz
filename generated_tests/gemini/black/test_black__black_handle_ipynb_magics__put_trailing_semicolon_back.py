import pytest
from black.handle_ipynb_magics import put_trailing_semicolon_back


def test_put_trailing_semicolon_back_false_noop():
    src = "x = 1\n"
    assert put_trailing_semicolon_back(src, False) == src


def test_put_trailing_semicolon_back_true_adds_semicolon():
    src = "x = 1\n"
    assert put_trailing_semicolon_back(src, True) == "x = 1;\n"


def test_put_trailing_semicolon_back_with_trailing_comment_and_newlines():
    src = "x = 1  # comment\n\n"
    result = put_trailing_semicolon_back(src, True)
    assert result == "x = 1;  # comment\n\n"


def test_put_trailing_semicolon_back_only_whitespace_raises():
    with pytest.raises(AssertionError, match="INTERNAL ERROR"):
        put_trailing_semicolon_back("   \n", True)
