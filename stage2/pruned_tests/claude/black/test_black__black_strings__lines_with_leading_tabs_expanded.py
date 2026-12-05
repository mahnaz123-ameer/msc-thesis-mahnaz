import pytest

from black.strings import lines_with_leading_tabs_expanded


def test_single_line_no_indent():
    assert lines_with_leading_tabs_expanded("hello") == ["hello"]


def test_empty_string():
    assert lines_with_leading_tabs_expanded("") == [""]


def test_multiple_lines_split():
    assert lines_with_leading_tabs_expanded("a\nb\nc") == ["a", "b", "c"]


def test_leading_tab_expanded_to_four():
    assert lines_with_leading_tabs_expanded("\tx") == ["    x"]


def test_two_leading_tabs():
    assert lines_with_leading_tabs_expanded("\t\tx") == ["        x"]


def test_spaces_then_tab_expanded_to_next_stop():
    assert lines_with_leading_tabs_expanded("  \tx") == ["    x"]


def test_spaces_preserved():
    assert lines_with_leading_tabs_expanded("    x") == ["    x"]


def test_inner_tabs_not_expanded():
    assert lines_with_leading_tabs_expanded("\ta\tb") == ["    a\tb"]


def test_no_leading_ws_inner_tab_kept():
    assert lines_with_leading_tabs_expanded("a\tb") == ["a\tb"]


def test_whitespace_only_line_kept_as_is():
    assert lines_with_leading_tabs_expanded("\t\t") == ["\t\t"]


def test_trailing_newline_gives_empty_last():
    assert lines_with_leading_tabs_expanded("a\n") == ["a", ""]


def test_mixed_lines():
    src = "def f():\n\treturn 1\n\t\tpass"
    assert lines_with_leading_tabs_expanded(src) == [
        "def f():",
        "    return 1",
        "        pass",
    ]


def test_crlf_line_breaks():
    assert lines_with_leading_tabs_expanded("a\r\n\tb") == ["a", "    b"]


def test_trailing_whitespace_preserved():
    assert lines_with_leading_tabs_expanded("\tx  ") == ["    x  "]


def test_non_string_raises():
    with pytest.raises(TypeError):
        lines_with_leading_tabs_expanded(None)
