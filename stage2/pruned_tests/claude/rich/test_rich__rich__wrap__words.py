import types

import pytest

from rich._wrap import words


def test_returns_generator():
    assert isinstance(words("hello"), types.GeneratorType)


def test_single_word():
    assert list(words("hello")) == [(0, 5, "hello")]


def test_two_words_include_trailing_space():
    assert list(words("hello world")) == [(0, 6, "hello "), (6, 11, "world")]


def test_multiple_spaces_attached_to_previous_word():
    assert list(words("a   b")) == [(0, 4, "a   "), (4, 5, "b")]


def test_trailing_whitespace_included():
    assert list(words("end  ")) == [(0, 5, "end  ")]


def test_newline_treated_as_whitespace():
    assert list(words("a\nb")) == [(0, 2, "a\n"), (2, 3, "b")]


def test_empty_string_yields_nothing():
    assert list(words("")) == []


def test_whitespace_only_yields_nothing():
    assert list(words("    ")) == []


def test_spans_match_text():
    text = "The quick  brown\tfox jumps"
    for start, end, word in words(text):
        assert text[start:end] == word


def test_words_concatenate_to_original_text():
    text = "lorem ipsum dolor sit amet"
    assert "".join(w for _, _, w in words(text)) == text


def test_spans_are_contiguous():
    text = "one two three four"
    result = list(words(text))
    for (_, end, _), (start, _, _) in zip(result, result[1:]):
        assert end == start


def test_punctuation_is_part_of_word():
    assert list(words("hi, there!")) == [(0, 4, "hi, "), (4, 10, "there!")]


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        list(words(None))
