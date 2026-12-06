import pytest
from rich.markup import escape, render






def test_escapes_tag():
    assert escape("[bold]") == "\\[bold]"


















def test_trailing_single_backslash():
    assert escape("foo\\") == "foo\\\\"


def test_trailing_double_backslash_unchanged():
    assert escape("foo\\\\") == "foo\\\\"


def test_roundtrip_through_render():
    text = "[bold]not bold[/bold]"
    assert render(escape(text)).plain == text


def test_roundtrip_with_trailing_backslash():
    text = "path\\"
    assert render(escape(text)).plain == text


def test_non_string_raises():
    with pytest.raises(TypeError):
        escape(None)
