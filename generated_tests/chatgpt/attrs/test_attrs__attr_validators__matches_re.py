import re

import pytest

from attr.validators import matches_re


def test_matches_re_accepts_full_matching_string():
    validator = matches_re(r"\d+")

    validator(None, None, "123")


def test_matches_re_rejects_non_matching_string():
    validator = matches_re(r"\d+")

    with pytest.raises(ValueError):
        validator(None, None, "abc")


def test_matches_re_rejects_partial_match_by_default():
    validator = matches_re(r"\d+")

    with pytest.raises(ValueError):
        validator(None, None, "123abc")


def test_matches_re_accepts_empty_string_with_empty_pattern():
    validator = matches_re(r"")

    validator(None, None, "")


def test_matches_re_rejects_non_empty_string_with_empty_pattern():
    validator = matches_re(r"")

    with pytest.raises(ValueError):
        validator(None, None, "abc")


def test_matches_re_accepts_precompiled_pattern():
    pattern = re.compile(r"\d+")
    validator = matches_re(pattern)

    validator(None, None, "123")


def test_matches_re_rejects_non_matching_precompiled_pattern():
    pattern = re.compile(r"\d+")
    validator = matches_re(pattern)

    with pytest.raises(ValueError):
        validator(None, None, "abc")


def test_matches_re_accepts_string_pattern_with_case_insensitive_flag():
    validator = matches_re(r"hello", flags=re.IGNORECASE)

    validator(None, None, "HELLO")


def test_matches_re_rejects_string_pattern_without_case_insensitive_flag():
    validator = matches_re(r"hello")

    with pytest.raises(ValueError):
        validator(None, None, "HELLO")


def test_matches_re_accepts_multiline_pattern_with_flags():
    validator = matches_re(r"^hello$", flags=re.MULTILINE, func=re.search)

    validator(None, None, "hello\nworld")


def test_matches_re_accepts_search_function():
    validator = matches_re(r"\d+", func=re.search)

    validator(None, None, "abc123def")


def test_matches_re_rejects_search_without_matching_substring():
    validator = matches_re(r"\d+", func=re.search)

    with pytest.raises(ValueError):
        validator(None, None, "abcdef")


def test_matches_re_accepts_match_function():
    validator = matches_re(r"\d+", func=re.match)

    validator(None, None, "123abc")


def test_matches_re_rejects_match_when_pattern_does_not_start_at_beginning():
    validator = matches_re(r"\d+", func=re.match)

    with pytest.raises(ValueError):
        validator(None, None, "abc123")


def test_matches_re_fullmatch_rejects_trailing_characters():
    validator = matches_re(r"hello", func=re.fullmatch)

    with pytest.raises(ValueError):
        validator(None, None, "hello!")


def test_matches_re_search_accepts_match_in_middle():
    validator = matches_re(r"hello", func=re.search)

    validator(None, None, "say hello world")


def test_matches_re_match_accepts_match_at_start():
    validator = matches_re(r"hello", func=re.match)

    validator(None, None, "hello world")


def test_matches_re_rejects_invalid_function():
    with pytest.raises(ValueError, match="'func' must be one of"):
        matches_re(r"\d+", func=str)


def test_matches_re_rejects_lambda_as_function():
    with pytest.raises(ValueError):
        matches_re(r"\d+", func=lambda pattern, string: None)


def test_matches_re_rejects_flags_with_precompiled_pattern():
    pattern = re.compile(r"\d+", re.IGNORECASE)

    with pytest.raises(TypeError, match="'flags' can only be used with a string pattern"):
        matches_re(pattern, flags=re.MULTILINE)


def test_matches_re_accepts_precompiled_pattern_without_flags():
    pattern = re.compile(r"hello", re.IGNORECASE)
    validator = matches_re(pattern)

    validator(None, None, "HELLO")


def test_matches_re_rejects_invalid_regex_string():
    with pytest.raises(re.error):
        matches_re(r"[")


def test_matches_re_rejects_invalid_regex_type():
    with pytest.raises(TypeError):
        matches_re(123)


def test_matches_re_rejects_none_pattern():
    with pytest.raises(TypeError):
        matches_re(None)


def test_matches_re_accepts_zero_flags_with_precompiled_pattern():
    pattern = re.compile(r"\d+")
    validator = matches_re(pattern, flags=0)

    validator(None, None, "123")


def test_matches_re_accepts_multiple_flags():
    validator = matches_re(
        r"hello.world",
        flags=re.IGNORECASE | re.DOTALL,
    )

    validator(None, None, "HELLO\nWORLD")


def test_matches_re_accepts_unicode_pattern():
    validator = matches_re(r"café")

    validator(None, None, "café")


def test_matches_re_rejects_different_unicode_string():
    validator = matches_re(r"café")

    with pytest.raises(ValueError):
        validator(None, None, "cafe")


def test_matches_re_accepts_special_regex_characters():
    validator = matches_re(r"\w+@\w+\.\w+")

    validator(None, None, "user@example.com")


def test_matches_re_rejects_invalid_email_format():
    validator = matches_re(r"\w+@\w+\.\w+")

    with pytest.raises(ValueError):
        validator(None, None, "user@example")


def test_matches_re_accepts_alternation():
    validator = matches_re(r"cat|dog")

    validator(None, None, "cat")
    validator(None, None, "dog")


def test_matches_re_rejects_unmatched_alternation():
    validator = matches_re(r"cat|dog")

    with pytest.raises(ValueError):
        validator(None, None, "bird")


def test_matches_re_accepts_anchored_pattern():
    validator = matches_re(r"^hello$")

    validator(None, None, "hello")


def test_matches_re_rejects_anchored_pattern_with_extra_characters():
    validator = matches_re(r"^hello$")

    with pytest.raises(ValueError):
        validator(None, None, "hello world")


def test_matches_re_accepts_whitespace_pattern():
    validator = matches_re(r"\s+")

    validator(None, None, "   ")


def test_matches_re_rejects_non_whitespace_string():
    validator = matches_re(r"\s+")

    with pytest.raises(ValueError):
        validator(None, None, "abc")


def test_matches_re_rejects_non_string_value():
    validator = matches_re(r"\d+")

    with pytest.raises(TypeError):
        validator(None, None, 123)


def test_matches_re_accepts_integer_flags():
    validator = matches_re(r"\d+", flags=0)

    validator(None, None, "123")


def test_matches_re_rejects_invalid_flags_type():
    with pytest.raises(TypeError):
        matches_re(r"\d+", flags="IGNORECASE")


def test_matches_re_validator_returns_none_on_success():
    validator = matches_re(r"\d+")

    assert validator(None, None, "123") is None


def test_matches_re_validator_uses_fullmatch_by_default():
    validator = matches_re(r"\d+")

    assert validator(None, None, "123") is None

    with pytest.raises(ValueError):
        validator(None, None, "123abc")


def test_matches_re_validator_uses_search_when_requested():
    validator = matches_re(r"\d+", func=re.search)

    assert validator(None, None, "abc123") is None


def test_matches_re_validator_uses_match_when_requested():
    validator = matches_re(r"\d+", func=re.match)

    assert validator(None, None, "123abc") is None
