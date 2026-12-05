import pytest
from rich.markup import escape, render


def test_plain_text_unchanged():
    assert escape("hello world") == "hello world"


def test_empty_string():
    assert escape("") == ""


def test_escapes_tag():
    assert escape("[bold]") == "\\[bold]"


def test_escapes_closing_tag():
    assert escape("[/bold]") == "\\[/bold]"


def test_escapes_multiple_tags():
    assert escape("[red]hi[/red]") == "\\[red]hi\\[/red]"


def test_escapes_color_hash_tag():
    assert escape("[#ff0000]") == "\\[#ff0000]"


def test_escapes_at_tag():
    assert escape("[@click]") == "\\[@click]"


def test_numeric_brackets_not_escaped():
    assert escape("list[0]") == "list[0]"


def test_uppercase_brackets_not_escaped():
    assert escape("[Bold]") == "[Bold]"


def test_unclosed_bracket_not_escaped():
    assert escape("[bold") == "[bold"


def test_existing_backslash_doubled():
    assert escape("\\[bold]") == "\\\\\\[bold]"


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
