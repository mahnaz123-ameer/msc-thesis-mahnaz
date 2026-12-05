import pytest

from rich.markup import MarkupError, render
from rich.text import Text


def test_render_plain_text_without_brackets_and_emoji_flag():
    rendered_with_emoji = render("Hello :smile:", emoji=True)
    assert isinstance(rendered_with_emoji, Text)
    assert "😄" in rendered_with_emoji.plain

    rendered_without_emoji = render("Hello :smile:", emoji=False)
    assert rendered_without_emoji.plain == "Hello :smile:"


def test_render_explicit_and_implicit_closing_tags():
    explicit = render("[bold red]Alert[/bold red] normal")
    assert explicit.plain == "Alert normal"
    assert len(explicit.spans) == 2

    implicit = render("[italic]Hello[/]")
    assert implicit.plain == "Hello"
    assert len(implicit.spans) == 1
    assert implicit.spans[0].style == "italic"


def test_render_escaped_brackets_and_unclosed_tag_edge_case():
    escaped = render("Literal \\[not a tag] and [bold]bold[/bold]")
    assert escaped.plain == "Literal [not a tag] and bold"

    unclosed = render("[bold]remains open")
    assert unclosed.plain == "remains open"
    assert len(unclosed.spans) == 1
    assert unclosed.spans[0].style == "bold"


def test_render_empty_string_and_click_handler_meta_tag():
    assert render("").plain == ""

    linked = render("Click [@click=open_url('https://example.com')]here[/]")
    assert linked.plain == "Click here"
    assert len(linked.spans) == 1


def test_render_unmatched_and_empty_closing_tags_raise_markup_error():
    with pytest.raises(MarkupError, match="doesn't match any open tag"):
        render("Text[/bold]")

    with pytest.raises(MarkupError, match="has nothing to close"):
        render("Text[/]")


def test_render_invalid_handler_params_and_input_types_raise_errors():
    with pytest.raises(MarkupError, match="error parsing"):
        render("Bad [@click=fn(]link[/]")

    with pytest.raises(TypeError):
        render(None)  # type: ignore[arg-type]
