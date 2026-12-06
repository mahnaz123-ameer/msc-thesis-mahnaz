import types

import pytest

from rich._wrap import words


def test_returns_generator():
    assert isinstance(words("hello"), types.GeneratorType)


def test_single_word():
    assert list(words("hello")) == [(0, 5, "hello")]


def test_two_words_include_trailing_space():
    assert list(words("hello world")) == [(0, 6, "hello "), (6, 11, "world")]








def test_empty_string_yields_nothing():
    assert list(words("")) == []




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




def test_none_raises_type_error():
    with pytest.raises(TypeError):
        list(words(None))
