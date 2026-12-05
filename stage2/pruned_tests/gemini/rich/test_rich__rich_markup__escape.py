import pytest
from rich.markup import escape


def test_escape_plain_text():
    assert escape("hello world") == "hello world"
    assert escape("") == ""


def test_escape_tags():
    assert escape("[bold]hello[/bold]") == r"\[bold]hello\[/bold]"
    assert escape("[red]text[/]") == r"\[red]text\[/]"
    assert escape("[#ff0000]color[/]") == r"\[#ff0000]color\[/]"
    assert escape("[@click=foo]bar[/]") == r"\[@click=foo]bar\[/]"


def test_escape_with_preceding_backslashes():
    assert escape(r"\\[bold]") == r"\\\\\[bold]"
    assert escape(r"\[bold]") == r"\\\[bold]"


def test_escape_trailing_backslash():
    assert escape("foo\\") == "foo\\\\"
    assert escape("foo\\\\") == "foo\\\\"


def test_escape_non_tag_brackets():
    # Brackets starting with digits or spaces are not markup tags
    assert escape("[123]") == "[123]"
    assert escape("[ foo]") == "[ foo]"


def test_escape_invalid_type():
    with pytest.raises(TypeError):
        escape(None)
