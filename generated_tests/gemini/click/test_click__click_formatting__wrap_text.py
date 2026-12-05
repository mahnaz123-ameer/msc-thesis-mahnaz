import pytest

from click.formatting import wrap_text


def test_wrap_text_normal_paragraph_wrapping():
    sample = "one two three four five six seven eight nine ten"
    wrapped = wrap_text(sample, width=15)

    assert all(len(line) <= 15 for line in wrapped.splitlines())
    assert wrapped.replace("\n", " ") == sample


def test_wrap_text_initial_and_subsequent_indents():
    wrapped = wrap_text(
        "alpha beta gamma delta epsilon zeta",
        width=18,
        initial_indent="> ",
        subsequent_indent="  ",
    )
    lines = wrapped.splitlines()

    assert lines[0].startswith("> ")
    assert all(line.startswith("  ") for line in lines[1:])


def test_wrap_text_does_not_break_long_or_hyphenated_words():
    wrapped_long = wrap_text("short supercalifragilisticexpialidocious end", width=10)
    assert "supercalifragilisticexpialidocious" in wrapped_long.splitlines()

    wrapped_hyphen = wrap_text("well-known-term another-long-identifier", width=12)
    assert "well-known-term" in wrapped_hyphen.splitlines()


def test_wrap_text_preserve_paragraphs_and_verbatim_backspace_block():
    text = (
        "First paragraph has several words that wrap cleanly.\n"
        "\n"
        "\b\n"
        "  unwrapped line one\n"
        "    unwrapped line two\n"
        "\n"
        "Third paragraph wraps normally again."
    )
    wrapped = wrap_text(text, width=25, preserve_paragraphs=True)
    paragraphs = wrapped.split("\n\n")

    assert len(paragraphs) == 3
    assert "  unwrapped line one\n    unwrapped line two" in paragraphs[1]


def test_wrap_text_empty_string_and_tabs_edge_cases():
    assert wrap_text("", width=40) == ""
    assert wrap_text("", width=40, preserve_paragraphs=True) == ""

    tabbed = wrap_text("col1\tcol2\tcol3", width=80)
    assert "\t" not in tabbed


def test_wrap_text_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        wrap_text(None)  # type: ignore[arg-type]

    with pytest.raises((TypeError, ValueError)):
        wrap_text("hello world", width=-1)

    with pytest.raises(TypeError):
        wrap_text("hello world", width="invalid")  # type: ignore[arg-type]
