import pytest

from click.formatting import wrap_text


def test_short_text_unchanged():
    assert wrap_text("hello world") == "hello world"


def test_empty_string():
    assert wrap_text("") == ""


def test_wraps_at_width():
    text = "aaa bbb ccc ddd"
    result = wrap_text(text, width=7)
    assert result == "aaa bbb\nccc ddd"
    for line in result.splitlines():
        assert len(line) <= 7


def test_initial_indent():
    result = wrap_text("hello world", width=20, initial_indent=">> ")
    assert result == ">> hello world"


def test_subsequent_indent():
    result = wrap_text("aaa bbb ccc", width=7, subsequent_indent="  ")
    lines = result.splitlines()
    assert lines[0] == "aaa bbb"
    assert lines[1] == "  ccc"


def test_long_word_not_broken():
    word = "x" * 30
    result = wrap_text(f"a {word} b", width=10)
    assert word in result.splitlines()


def test_hyphenated_word_not_broken():
    result = wrap_text("foo --some-long-option bar", width=12)
    assert "--some-long-option" in result.splitlines()


def test_tabs_expanded():
    result = wrap_text("a\tb", width=78)
    assert "\t" not in result


def test_paragraphs_preserved():
    text = "first para line one\nline two\n\nsecond para"
    result = wrap_text(text, width=78, preserve_paragraphs=True)
    assert result == "first para line one line two\n\nsecond para"


def test_without_preserve_paragraphs_keeps_newlines_as_whitespace():
    text = "one\n\ntwo"
    result = wrap_text(text, width=78)
    assert "one" in result and "two" in result


def test_no_rewrap_block():
    text = "\b\nline one\nline two\n\nnormal text here"
    result = wrap_text(text, width=78, preserve_paragraphs=True)
    parts = result.split("\n\n")
    assert parts[0] == "line one\nline two"
    assert parts[1] == "normal text here"


def test_paragraph_indent_preserved():
    text = "  indented para text"
    result = wrap_text(text, width=78, preserve_paragraphs=True)
    assert result == "  indented para text"


def test_paragraph_indent_applied_to_wrapped_lines():
    text = "  aaa bbb ccc ddd"
    result = wrap_text(text, width=9, preserve_paragraphs=True)
    for line in result.splitlines():
        assert line.startswith("  ")


def test_ansi_codes_do_not_count_toward_width():
    red = "\033[31m"
    reset = "\033[0m"
    text = f"{red}aaa{reset} {red}bbb{reset}"
    result = wrap_text(text, width=7)
    assert "\n" not in result


def test_multiple_paragraphs_count():
    text = "a\n\nb\n\nc"
    result = wrap_text(text, preserve_paragraphs=True)
    assert result.split("\n\n") == ["a", "b", "c"]


def test_none_text_raises():
    with pytest.raises(AttributeError):
        wrap_text(None)


def test_returns_str():
    assert isinstance(wrap_text("abc def", width=3), str)
