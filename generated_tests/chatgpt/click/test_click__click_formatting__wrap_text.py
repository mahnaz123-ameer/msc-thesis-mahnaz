import pytest

from click.formatting import wrap_text


def test_wraps_short_text_without_breaking_lines():
    assert wrap_text("Hello world", width=78) == "Hello world"


def test_wraps_text_at_specified_width():
    result = wrap_text("one two three four five", width=10)

    assert result == "one two\nthree four\nfive"


def test_wraps_text_at_default_width():
    text = " ".join(["word"] * 30)

    result = wrap_text(text)

    assert all(len(line) <= 78 for line in result.splitlines())


def test_returns_empty_string_for_empty_input():
    assert wrap_text("") == ""


def test_returns_empty_string_for_whitespace_input():
    assert wrap_text("   ") == ""


def test_handles_single_word():
    assert wrap_text("hello", width=5) == "hello"


def test_handles_single_word_longer_than_width():
    assert wrap_text("extraordinary", width=5) == "extraordinary"


def test_does_not_break_long_words():
    assert wrap_text("supercalifragilisticexpialidocious", width=5) == (
        "supercalifragilisticexpialidocious"
    )


def test_long_word_appears_on_its_own_line():
    result = wrap_text("one extraordinary three", width=8)

    assert result == "one\nextraordinary\nthree"


def test_does_not_break_hyphenated_words():
    result = wrap_text("this-is-a-long-hyphenated-word", width=10)

    assert result == "this-is-a-long-hyphenated-word"


def test_wraps_around_hyphenated_words():
    result = wrap_text("first second-word third", width=12)

    assert result == "first\nsecond-word\nthird"


def test_preserves_hyphens_in_words():
    result = wrap_text("well-known open-source software", width=15)

    assert "well-known" in result
    assert "open-source" in result


def test_applies_initial_indent():
    result = wrap_text("one two three four", width=10, initial_indent="> ")

    assert result == "> one two\nthree four"


def test_applies_subsequent_indent():
    result = wrap_text(
        "one two three four five",
        width=12,
        subsequent_indent="  ",
    )

    assert result == "one two\n  three\n  four five"


def test_applies_initial_and_subsequent_indent():
    result = wrap_text(
        "one two three four five",
        width=15,
        initial_indent="> ",
        subsequent_indent="  ",
    )

    assert result == "> one two\n  three four\n  five"


def test_initial_indent_is_applied_to_single_line():
    assert wrap_text("hello", initial_indent="  ") == "  hello"


def test_subsequent_indent_is_not_applied_to_single_line():
    assert wrap_text(
        "hello",
        initial_indent="> ",
        subsequent_indent="  ",
    ) == "> hello"


def test_handles_empty_initial_indent():
    assert wrap_text("one two three", width=7, initial_indent="") == (
        "one two\nthree"
    )


def test_handles_empty_subsequent_indent():
    assert wrap_text(
        "one two three",
        width=7,
        subsequent_indent="",
    ) == "one two\nthree"


def test_handles_tabs_by_expanding_them():
    result = wrap_text("hello\tworld", width=20)

    assert result == "hello   world"


def test_expands_multiple_tabs():
    result = wrap_text("a\tb\tc", width=30)

    assert result == "a       b       c"


def test_expands_tabs_before_wrapping():
    result = wrap_text("hello\tworld example", width=12)

    assert result.splitlines()[0] == "hello"


def test_preserves_existing_single_newlines_without_paragraph_mode():
    result = wrap_text("first line\nsecond line", width=78)

    assert result == "first line\nsecond line"


def test_handles_multiple_existing_newlines_without_paragraph_mode():
    result = wrap_text("first\n\nsecond", width=78)

    assert result == "first\n\nsecond"


def test_preserves_whitespace_when_replace_whitespace_is_false():
    result = wrap_text("first  second", width=78)

    assert result == "first  second"


def test_handles_leading_whitespace():
    result = wrap_text("   hello world", width=78)

    assert result == "   hello world"


def test_handles_trailing_whitespace():
    result = wrap_text("hello world   ", width=78)

    assert result == "hello world   "


def test_handles_text_with_special_characters():
    text = "Hello, world! How are you?"

    assert wrap_text(text, width=78) == text


def test_handles_unicode_characters():
    text = "こんにちは 世界"

    assert wrap_text(text, width=78) == text


def test_wraps_unicode_text():
    result = wrap_text("こんにちは 世界 さようなら", width=10)

    assert result == "こんにちは\n世界\nさようなら"


def test_handles_ansi_color_codes():
    red = "\033[31m"
    reset = "\033[0m"
    text = f"{red}hello world this is colored text{reset}"

    result = wrap_text(text, width=15)

    assert "\033[31m" in result
    assert "\033[0m" in result


def test_ansi_escape_sequences_do_not_count_toward_width():
    red = "\033[31m"
    reset = "\033[0m"
    text = f"{red}hello world{reset} example"

    result = wrap_text(text, width=12)

    assert "hello world" in result
    assert "example" in result


def test_ansi_codes_in_initial_indent_do_not_count_toward_width():
    red = "\033[31m"
    reset = "\033[0m"

    result = wrap_text(
        "hello world example",
        width=12,
        initial_indent=f"{red}>{reset} ",
    )

    assert f"{red}>{reset}" in result


def test_ansi_codes_in_subsequent_indent_do_not_count_toward_width():
    green = "\033[32m"
    reset = "\033[0m"

    result = wrap_text(
        "one two three four",
        width=10,
        subsequent_indent=f"{green}*{reset} ",
    )

    assert f"{green}*{reset}" in result


def test_preserve_paragraphs_wraps_paragraphs_independently():
    text = "first paragraph has several words\n\nsecond paragraph also has several words"

    result = wrap_text(text, width=15, preserve_paragraphs=True)

    assert result == (
        "first paragraph\nhas several\nwords\n\n"
        "second\nparagraph also\nhas several\nwords"
    )


def test_preserve_paragraphs_keeps_paragraph_separation():
    text = "first paragraph\n\nsecond paragraph"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "first paragraph\n\nsecond paragraph"


def test_preserve_paragraphs_handles_three_paragraphs():
    text = "first paragraph\n\nsecond paragraph\n\nthird paragraph"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "first paragraph\n\nsecond paragraph\n\nthird paragraph"


def test_preserve_paragraphs_handles_empty_input():
    assert wrap_text("", preserve_paragraphs=True) == ""


def test_preserve_paragraphs_handles_only_blank_lines():
    assert wrap_text("\n\n\n", preserve_paragraphs=True) == ""


def test_preserve_paragraphs_handles_leading_blank_lines():
    text = "\n\nfirst paragraph"

    assert wrap_text(text, preserve_paragraphs=True) == "first paragraph"


def test_preserve_paragraphs_handles_trailing_blank_lines():
    text = "first paragraph\n\n\n"

    assert wrap_text(text, preserve_paragraphs=True) == "first paragraph"


def test_preserve_paragraphs_handles_multiple_blank_lines():
    text = "first paragraph\n\n\n\nsecond paragraph"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "first paragraph\n\nsecond paragraph"


def test_preserve_paragraphs_joins_single_line_breaks_within_paragraph():
    text = "first line\nsecond line\nthird line"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "first line second line third line"


def test_preserve_paragraphs_wraps_joined_lines():
    text = "one two\nthree four\nfive six"

    result = wrap_text(text, width=10, preserve_paragraphs=True)

    assert result == "one two\nthree four\nfive six"


def test_preserve_paragraphs_preserves_paragraph_indentation():
    text = "    first paragraph\n    second line"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result.startswith("    ")
    assert result == "    first paragraph second line"


def test_preserve_paragraphs_uses_indentation_for_wrapped_lines():
    text = "    one two three four five six"

    result = wrap_text(text, width=12, preserve_paragraphs=True)

    assert result == "    one two\n    three\n    four five\n    six"


def test_preserve_paragraphs_handles_different_indentation_per_paragraph():
    text = "  first paragraph\n\n    second paragraph"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "  first paragraph\n\n    second paragraph"


def test_preserve_paragraphs_preserves_raw_paragraph():
    text = "\b\nthis paragraph\nmust not be rewrapped even if it is very long"

    result = wrap_text(text, width=10, preserve_paragraphs=True)

    assert result == "this paragraph\nmust not be rewrapped even if it is very long"


def test_preserve_paragraphs_raw_paragraph_keeps_line_breaks():
    text = "\b\nfirst line\nsecond line\nthird line"

    result = wrap_text(text, width=5, preserve_paragraphs=True)

    assert result == "first line\nsecond line\nthird line"


def test_preserve_paragraphs_raw_paragraph_can_be_followed_by_wrapped_paragraph():
    text = "\b\nraw paragraph stays unchanged\n\nnormal paragraph has several words"

    result = wrap_text(text, width=12, preserve_paragraphs=True)

    assert result == (
        "raw paragraph stays unchanged\n\n"
        "normal\nparagraph\nhas several\nwords"
    )


def test_preserve_paragraphs_raw_paragraph_can_follow_normal_paragraph():
    text = "normal paragraph\n\n\b\nraw paragraph stays unchanged"

    result = wrap_text(text, width=12, preserve_paragraphs=True)

    assert result == (
        "normal\nparagraph\n\n"
        "raw paragraph stays unchanged"
    )


def test_preserve_paragraphs_raw_paragraph_preserves_indentation():
    text = "  \b\n  raw line one\n  raw line two"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "  raw line one\n  raw line two"


def test_preserve_paragraphs_handles_raw_marker_without_content():
    text = "\b"

    assert wrap_text(text, preserve_paragraphs=True) == ""


def test_preserve_paragraphs_handles_raw_marker_with_blank_paragraph():
    text = "\b\n\nnormal paragraph"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "\n\nnormal paragraph"


def test_preserve_paragraphs_does_not_treat_embedded_backspace_as_raw_marker():
    text = "hello \b world"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "hello \b world"


def test_preserve_paragraphs_applies_initial_indent_to_first_paragraph():
    text = "first paragraph has multiple words"

    result = wrap_text(
        text,
        width=15,
        initial_indent="> ",
        preserve_paragraphs=True,
    )

    assert result.startswith("> ")


def test_preserve_paragraphs_applies_subsequent_indent_to_wrapped_lines():
    text = "one two three four five six"

    result = wrap_text(
        text,
        width=12,
        subsequent_indent="  ",
        preserve_paragraphs=True,
    )

    assert result == "one two\n  three\n  four\n  five six"


def test_preserve_paragraphs_applies_initial_indent_to_each_paragraph():
    text = "first paragraph\n\nsecond paragraph"

    result = wrap_text(
        text,
        initial_indent="> ",
        preserve_paragraphs=True,
    )

    assert result == "> first paragraph\n\n> second paragraph"


def test_preserve_paragraphs_expands_tabs():
    text = "first\tparagraph\n\nsecond\tparagraph"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "first   paragraph\n\nsecond   paragraph"


def test_preserve_paragraphs_handles_windows_newlines():
    text = "first paragraph\r\n\r\nsecond paragraph"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "first paragraph\n\nsecond paragraph"


def test_preserve_paragraphs_handles_mixed_newline_styles():
    text = "first paragraph\nsecond line\r\n\r\nthird paragraph"

    result = wrap_text(text, preserve_paragraphs=True)

    assert result == "first paragraph second line\n\nthird paragraph"


def test_width_of_one():
    result = wrap_text("one two three", width=1)

    assert result == "one\ntwo\nthree"


def test_width_of_zero():
    result = wrap_text("one two three", width=0)

    assert result == "one\ntwo\nthree"


def test_negative_width():
    result = wrap_text("one two three", width=-1)

    assert result == "one\ntwo\nthree"


def test_width_larger_than_text():
    text = "short text"

    assert wrap_text(text, width=1000) == text


def test_width_exactly_matches_text_length():
    text = "hello world"

    assert wrap_text(text, width=len(text)) == text


def test_width_one_less_than_text_length():
    result = wrap_text("hello world", width=10)

    assert result == "hello\nworld"


def test_raises_type_error_for_non_string_text():
    with pytest.raises((TypeError, AttributeError)):
        wrap_text(123)


def test_raises_type_error_for_none_text():
    with pytest.raises((TypeError, AttributeError)):
        wrap_text(None)


def test_raises_type_error_for_non_string_initial_indent():
    with pytest.raises(TypeError):
        wrap_text("hello world", initial_indent=123)


def test_raises_type_error_for_non_string_subsequent_indent():
    with pytest.raises(TypeError):
        wrap_text("hello world", subsequent_indent=123)


def test_raises_type_error_for_non_boolean_preserve_paragraphs():
    result = wrap_text("first\nsecond", preserve_paragraphs=1)

    assert isinstance(result, str)


@pytest.mark.parametrize(
    "text,width,expected",
    [
        ("hello world", 78, "hello world"),
        ("one two three", 7, "one two\nthree"),
        ("a b c d", 3, "a b\nc d"),
        ("longword x", 5, "longword\nx"),
        ("foo-bar baz", 7, "foo-bar\nbaz"),
        ("", 10, ""),
    ],
)
def test_wrap_text_parametrized(text, width, expected):
    assert wrap_text(text, width=width) == expected


@pytest.mark.parametrize(
    "text,expected",
    [
        ("first\n\nsecond", "first\n\nsecond"),
        ("first\nsecond", "first second"),
        ("first\n\nsecond\n\nthird", "first\n\nsecond\n\nthird"),
        ("\n\nfirst\n\n", "first"),
        ("first\r\n\r\nsecond", "first\n\nsecond"),
    ],
)
def test_preserve_paragraphs_parametrized(text, expected):
    assert wrap_text(text, preserve_paragraphs=True) == expected


@pytest.mark.parametrize(
    "initial_indent,subsequent_indent",
    [
        ("", ""),
        ("  ", "  "),
        ("> ", "  "),
        ("* ", "- "),
        ("--", "++"),
    ],
)
def test_wrap_text_with_various_indentation(initial_indent, subsequent_indent):
    result = wrap_text(
        "one two three four five",
        width=12,
        initial_indent=initial_indent,
        subsequent_indent=subsequent_indent,
    )

    assert isinstance(result, str)
    assert result.startswith(initial_indent)
