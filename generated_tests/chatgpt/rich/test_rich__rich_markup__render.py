import pytest

from rich.markup import render
from rich.markup import MarkupError
from rich.style import Style
from rich.text import Text


def test_render_plain_text():
    result = render("Hello world")
    assert isinstance(result, Text)
    assert result.plain == "Hello world"


def test_render_empty_string():
    result = render("")
    assert isinstance(result, Text)
    assert result.plain == ""


def test_render_plain_text_without_markup():
    result = render("Hello, Rich!")
    assert result.plain == "Hello, Rich!"
    assert result.spans == []


def test_render_bold_markup():
    result = render("[bold]Hello[/bold]")
    assert result.plain == "Hello"
    assert result.spans[0].style == "bold"


def test_render_italic_markup():
    result = render("[italic]Hello[/italic]")
    assert result.plain == "Hello"
    assert result.spans[0].style == "italic"


def test_render_underline_markup():
    result = render("[underline]Hello[/underline]")
    assert result.plain == "Hello"
    assert result.spans[0].style == "underline"


def test_render_color_markup():
    result = render("[red]Hello[/red]")
    assert result.plain == "Hello"
    assert result.spans[0].style == "red"


def test_render_background_color_markup():
    result = render("[on blue]Hello[/on blue]")
    assert result.plain == "Hello"
    assert result.spans[0].style == "on blue"


def test_render_nested_styles():
    result = render("[bold]Hello [italic]world[/italic][/bold]")
    assert result.plain == "Hello world"
    assert len(result.spans) == 2


def test_render_nested_styles_with_implicit_close():
    result = render("[bold]Hello [italic]world[/][/]")
    assert result.plain == "Hello world"
    assert len(result.spans) == 2


def test_render_implicit_close():
    result = render("[bold]Hello[/]")
    assert result.plain == "Hello"
    assert result.spans[0].style == "bold"


def test_render_multiple_independent_styles():
    result = render("[bold]One[/bold] [red]Two[/red]")
    assert result.plain == "One Two"
    assert len(result.spans) == 2


def test_render_style_applies_to_empty_text():
    result = render("[bold][/bold]")
    assert result.plain == ""
    assert result.spans == []


def test_render_unclosed_tag_applies_to_end():
    result = render("[bold]Hello")
    assert result.plain == "Hello"
    assert result.spans[0].style == "bold"


def test_render_unclosed_nested_tags():
    result = render("[bold]Hello [italic]world")
    assert result.plain == "Hello world"
    assert len(result.spans) == 2


def test_render_escaped_opening_bracket():
    result = render(r"\[bold]Hello")
    assert result.plain == "[bold]Hello"


def test_render_literal_brackets():
    result = render(r"\[not markup]")
    assert result.plain == "[not markup]"


def test_render_text_containing_closing_bracket():
    result = render("Hello ] world")
    assert result.plain == "Hello ] world"


def test_render_multiple_words_inside_markup():
    result = render("[bold]one two three[/bold]")
    assert result.plain == "one two three"


def test_render_markup_with_newlines():
    result = render("[bold]Hello\nworld[/bold]")
    assert result.plain == "Hello\nworld"
    assert result.spans[0].style == "bold"


def test_render_style_argument_as_string():
    result = render("Hello", style="red")
    assert result.plain == "Hello"
    assert result.style == Style.parse("red")


def test_render_style_argument_as_style_object():
    style = Style(color="green", bold=True)
    result = render("Hello", style=style)
    assert result.plain == "Hello"
    assert result.style == style


def test_render_markup_combines_base_style_and_tag_style():
    result = render("[bold]Hello[/bold]", style="red")
    assert result.plain == "Hello"
    assert result.style == Style.parse("red")
    assert result.spans[0].style == "bold"


def test_render_emoji_replacement_enabled():
    result = render(":smile:")
    assert result.plain != ":smile:"


def test_render_emoji_replacement_disabled():
    result = render(":smile:", emoji=False)
    assert result.plain == ":smile:"


def test_render_emoji_inside_markup():
    result = render("[bold]:smile:[/bold]")
    assert result.plain != ":smile:"
    assert result.spans[0].style == "bold"


def test_render_emoji_inside_markup_when_disabled():
    result = render("[bold]:smile:[/bold]", emoji=False)
    assert result.plain == ":smile:"


def test_render_emoji_variant_text():
    result = render(":heart:", emoji_variant="text")
    assert isinstance(result, Text)
    assert result.plain


def test_render_emoji_variant_emoji():
    result = render(":heart:", emoji_variant="emoji")
    assert isinstance(result, Text)
    assert result.plain


def test_render_unknown_emoji_code_remains_unchanged():
    result = render(":not_a_real_emoji_code:")
    assert result.plain == ":not_a_real_emoji_code:"


def test_render_invalid_closing_tag_raises_markup_error():
    with pytest.raises(MarkupError):
        render("[/bold]")


def test_render_mismatched_closing_tag_raises_markup_error():
    with pytest.raises(MarkupError):
        render("[bold]Hello[/italic]")


def test_render_unmatched_implicit_closing_tag_raises_markup_error():
    with pytest.raises(MarkupError):
        render("[/]")


def test_render_invalid_markup_tag_syntax_raises_markup_error():
    with pytest.raises(MarkupError):
        render("[bold]Hello[/red]")


def test_render_non_string_markup_raises_type_error():
    with pytest.raises(TypeError):
        render(123)


def test_render_none_markup_raises_type_error():
    with pytest.raises(TypeError):
        render(None)


def test_render_invalid_style_type_raises_error():
    with pytest.raises((TypeError, AttributeError)):
        render("Hello", style=123)


def test_render_invalid_emoji_variant_raises_error():
    with pytest.raises((ValueError, TypeError)):
        render("Hello", emoji_variant="invalid")


def test_render_meta_tag_without_parameters():
    result = render("[@click]Hello[/@click]")
    assert result.plain == "Hello"
    assert result.spans


def test_render_meta_tag_with_tuple_parameters():
    result = render("[@click (1, 2)]Hello[/@click]")
    assert result.plain == "Hello"
    assert result.spans


def test_render_meta_tag_with_string_parameters():
    result = render("[@click 'hello']Hello[/@click]")
    assert result.plain == "Hello"
    assert result.spans


def test_render_meta_tag_with_invalid_parameters_raises_markup_error():
    with pytest.raises(MarkupError):
        render("[@click invalid syntax !!!]Hello[/@click]")


def test_render_style_name_is_normalized():
    result = render("[BOLD]Hello[/BOLD]")
    assert result.plain == "Hello"
    assert result.spans[0].style == "bold"


def test_render_span_positions_are_correct():
    result = render("A[bold]BC[/bold]D")
    assert result.plain == "ABCD"
    assert result.spans[0].start == 1
    assert result.spans[0].end == 3


def test_render_multiple_spans_are_ordered_by_start():
    result = render("[bold]A[/bold][red]B[/red]")
    assert result.plain == "AB"
    assert [span.start for span in result.spans] == sorted(
        span.start for span in result.spans
    )
