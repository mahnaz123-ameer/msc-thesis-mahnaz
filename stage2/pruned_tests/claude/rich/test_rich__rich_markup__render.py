import pytest

from rich.errors import MarkupError
from rich.markup import render
from rich.style import Style
from rich.text import Span, Text


def test_plain_text():
    result = render("hello")
    assert isinstance(result, Text)
    assert result.plain == "hello"
    assert result.spans == []


def test_empty_string():
    result = render("")
    assert result.plain == ""
    assert result.spans == []


def test_base_style_without_markup():
    assert render("hello", style="red").style == "red"


def test_base_style_with_markup():
    result = render("[bold]hello[/]", style="red")
    assert result.style == "red"
    assert result.spans == [Span(0, 5, "bold")]


def test_style_object_as_base_style():
    style = Style(bold=True)
    assert render("hello", style=style).style == style


def test_simple_tag():
    result = render("[bold]hello[/bold] world")
    assert result.plain == "hello world"
    assert result.spans == [Span(0, 5, "bold")]


def test_implicit_close():
    result = render("a [red]b[/] c")
    assert result.plain == "a b c"
    assert result.spans == [Span(2, 3, "red")]


def test_style_alias_matches_full_closing_name():
    assert render("[b]x[/bold]").spans == [Span(0, 1, "bold")]


def test_closing_tag_with_surrounding_space():
    assert render("[bold]x[/ bold ]").spans == [Span(0, 1, "bold")]


def test_nested_tags_preserve_order():
    result = render("[bold][italic]x[/][/]")
    assert result.spans == [Span(0, 1, "bold"), Span(0, 1, "italic")]


def test_overlapping_tags():
    result = render("[bold]a[italic]b[/bold]c[/italic]")
    assert result.plain == "abc"
    assert result.spans == [Span(0, 2, "bold"), Span(1, 3, "italic")]


def test_unclosed_tag_extends_to_end():
    assert render("a[bold]bc").spans == [Span(1, 3, "bold")]


def test_multiple_unclosed_tags():
    result = render("[bold][italic]x")
    assert result.spans == [Span(0, 1, "bold"), Span(0, 1, "italic")]


def test_empty_tag_pair_has_no_text():
    assert render("[bold][/bold]").plain == ""


def test_tag_with_parameters():
    result = render("[link=https://example.com]site[/link]")
    assert result.plain == "site"
    assert result.spans == [Span(0, 4, "link https://example.com")]


def test_escaped_tag_is_literal():
    result = render(r"\[bold]hello")
    assert result.plain == "[bold]hello"
    assert result.spans == []


@pytest.mark.parametrize("value", ["[]", "[1]", "a [ b", "a ] b"])
def test_non_tag_brackets_are_literal(value):
    assert render(value).plain == value


def test_emoji_is_replaced_without_markup():
    assert render(":smiley:").plain == "\U0001f603"


def test_emoji_is_replaced_inside_markup():
    assert render("[bold]:smiley:[/]").plain == "\U0001f603"


@pytest.mark.parametrize("value", [":smiley:", "[bold]:smiley:[/]"])
def test_emoji_can_be_disabled(value):
    assert render(value, emoji=False).plain == ":smiley:"


def test_text_emoji_variant_without_markup():
    assert render(":heart:", emoji_variant="text").plain == "\u2764\ufe0e"


def test_emoji_emoji_variant_without_markup():
    assert render(":heart:", emoji_variant="emoji").plain == "\u2764\ufe0f"


def test_default_emoji_variant_is_not_applied_in_markup_path():
    result = render("[bold]:heart:[/]", emoji_variant="text")
    assert result.plain == "\u2764"


def test_unknown_emoji_name_is_unchanged():
    value = ":not_a_real_emoji_name:"
    assert render(value).plain == value


def test_meta_tag_without_parameters():
    result = render("[@click]x[/]")
    assert result.spans[0].style.meta == {"@click": ()}


def test_meta_handler_without_arguments():
    result = render("[@click=handler]x[/@click]")
    assert result.spans[0].style.meta == {"@click": ("handler", ())}


def test_meta_handler_with_one_argument():
    result = render("[@click=handler('a')]x[/]")
    assert result.spans[0].style.meta == {"@click": ("handler", ("a",))}


def test_meta_handler_with_multiple_arguments():
    result = render("[@click=handler(1, 2)]x[/]")
    assert result.spans[0].style.meta == {"@click": ("handler", (1, 2))}


def test_meta_literal_parameters_without_handler():
    result = render("[@click=(1, 2)]x[/]")
    assert result.spans[0].style.meta == {"@click": (1, 2)}


def test_meta_syntax_error_raises_markup_error():
    with pytest.raises(MarkupError, match="error parsing"):
        render("[@click=(1,]x[/]")


def test_meta_non_literal_argument_raises_markup_error():
    with pytest.raises(MarkupError, match="error parsing"):
        render("[@click=handler(foo)]x[/]")


def test_implicit_close_with_nothing_open_raises():
    with pytest.raises(MarkupError, match="nothing to close"):
        render("hello[/]")


def test_unmatched_explicit_close_raises():
    with pytest.raises(MarkupError, match="doesn't match any open tag"):
        render("hello[/bold]")


def test_wrong_closing_tag_raises():
    with pytest.raises(MarkupError, match="doesn't match any open tag"):
        render("[bold]hello[/italic]")


def test_closing_same_tag_twice_raises():
    with pytest.raises(MarkupError):
        render("[bold]x[/bold][/bold]")


@pytest.mark.parametrize("value", [None, 123, b"hello"])
def test_invalid_markup_type_raises_type_error(value):
    with pytest.raises(TypeError):
        render(value)
