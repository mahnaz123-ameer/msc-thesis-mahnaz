import pytest
from black.strings import lines_with_leading_tabs_expanded


def test_lines_with_leading_tabs_expanded_basic():
    assert lines_with_leading_tabs_expanded("\tfoo\n\t\tbar") == ["    foo", "        bar"]


def test_lines_with_leading_tabs_expanded_preserves_internal_tabs():
    assert lines_with_leading_tabs_expanded("\ta\tb") == ["    a\tb"]


def test_lines_with_leading_tabs_expanded_empty_and_whitespace_lines():
    assert lines_with_leading_tabs_expanded("\t\n   \nfoo") == ["\t", "   ", "foo"]


def test_lines_with_leading_tabs_expanded_no_leading_whitespace():
    assert lines_with_leading_tabs_expanded("hello\nworld") == ["hello", "world"]


def test_lines_with_leading_tabs_expanded_empty_string():
    assert lines_with_leading_tabs_expanded("") == [""]


def test_lines_with_leading_tabs_expanded_invalid_input():
    with pytest.raises(TypeError):
        lines_with_leading_tabs_expanded(None)  # type: ignore[arg-type]
