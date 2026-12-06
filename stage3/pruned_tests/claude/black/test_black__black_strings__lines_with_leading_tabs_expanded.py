import pytest

from black.strings import lines_with_leading_tabs_expanded






def test_multiple_lines_split():
    assert lines_with_leading_tabs_expanded("a\nb\nc") == ["a", "b", "c"]


def test_leading_tab_expanded_to_four():
    assert lines_with_leading_tabs_expanded("\tx") == ["    x"]












def test_whitespace_only_line_kept_as_is():
    assert lines_with_leading_tabs_expanded("\t\t") == ["\t\t"]




def test_mixed_lines():
    src = "def f():\n\treturn 1\n\t\tpass"
    assert lines_with_leading_tabs_expanded(src) == [
        "def f():",
        "    return 1",
        "        pass",
    ]


def test_crlf_line_breaks():
    assert lines_with_leading_tabs_expanded("a\r\n\tb") == ["a", "    b"]




def test_non_string_raises():
    with pytest.raises(TypeError):
        lines_with_leading_tabs_expanded(None)
