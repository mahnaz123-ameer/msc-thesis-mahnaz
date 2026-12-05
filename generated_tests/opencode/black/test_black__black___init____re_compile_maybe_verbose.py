import re

import pytest

from black import re_compile_maybe_verbose


def test_simple_pattern_matches():
    pattern = re_compile_maybe_verbose(r"foo")
    assert pattern.search("foobar") is not None
    assert pattern.search("bar") is None


def test_returns_compiled_pattern():
    pattern = re_compile_maybe_verbose(r"abc")
    assert isinstance(pattern, re.Pattern)


def test_pattern_with_groups():
    pattern = re_compile_maybe_verbose(r"(\d+)-(\w+)")
    match = pattern.search("123-abc")
    assert match is not None
    assert match.group(1) == "123"
    assert match.group(2) == "abc"


def test_multiline_string_enables_verbose_mode():
    # Verbose mode allows whitespace and comments to be ignored in the pattern.
    regex = r"""
        ^
        foo
        -
        bar
        $
    """
    pattern = re_compile_maybe_verbose(regex)
    assert pattern.match("foo-bar") is not None
    assert pattern.match("foo - bar") is None


def test_verbose_mode_with_inline_comment():
    regex = r"""
        hello  # greeting
        \s+
        world  # subject
    """
    pattern = re_compile_maybe_verbose(regex)
    assert pattern.search("hello   world") is not None


def test_no_newline_does_not_enable_verbose_mode():
    # Without a newline, spaces are significant (not verbose mode).
    pattern = re_compile_maybe_verbose(r"foo bar")
    assert pattern.search("foo bar") is not None
    assert pattern.search("foobar") is None


def test_empty_string_pattern():
    pattern = re_compile_maybe_verbose("")
    assert pattern.search("") is not None
    assert pattern.search("anything") is not None


def test_special_characters():
    pattern = re_compile_maybe_verbose(r"^a\.b\*c$")
    assert pattern.match("a.b*c") is not None
    assert pattern.match("aXb*c") is None


def test_invalid_regex_raises_error():
    with pytest.raises(re.error):
        re_compile_maybe_verbose(r"(unclosed")


def test_invalid_verbose_regex_raises_error():
    with pytest.raises(re.error):
        re_compile_maybe_verbose("(\n  unclosed")


def test_anchors_and_full_match_behavior():
    pattern = re_compile_maybe_verbose(r"^start.*end$")
    assert pattern.match("start middle end") is not None
    assert pattern.match(" start end") is None


def test_newline_only_triggers_verbose_prefix():
    # A pattern containing a newline should be compiled in verbose mode.
    # In verbose mode, unescaped spaces are ignored.
    regex = "foo bar\n"
    pattern = re_compile_maybe_verbose(regex)
    assert pattern.search("foobar") is not None
    assert pattern.search("foo bar") is None


def test_character_class_with_newline_verbose():
    regex = r"""
        [0-9]+
        \.
        [0-9]+
    """
    pattern = re_compile_maybe_verbose(regex)
    match = pattern.search("version 3.14")
    assert match is not None
    assert match.group(0) == "3.14"
