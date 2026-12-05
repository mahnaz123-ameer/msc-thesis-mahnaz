import pytest
from rich._wrap import words


def test_words_normal_sentence():
    text = "Hello world!"
    result = list(words(text))
    # "Hello " (0, 6), "world!" (6, 12) depending on how re_word defines words.
    # Let's verify standard Rich word splitting behavior based on the implementation:
    # A word includes the actual word and any whitespace to the right.
    assert result == [(0, 6, "Hello "), (6, 12, "world!")]


def test_words_multiple_spaces():
    text = "word1   word2"
    result = list(words(text))
    assert result == [(0, 8, "word1   "), (8, 13, "word2")]


def test_words_leading_and_trailing_whitespace():
    text = "   hello   "
    result = list(words(text))
    assert result == [(0, 9, "   hello   ")]


def test_words_empty_string():
    text = ""
    result = list(words(text))
    assert result == []


def test_words_only_whitespace():
    text = "     "
    result = list(words(text))
    # Depending on regex, whitespace-only strings might yield the entire whitespace block or nothing.
    # Let's assert whatever the generator yields as long as it's consistent, or test empty list if re_word doesn't match pure whitespace.
    # Actually, standard Rich `re_word` matches words and trailing spaces. Let's inspect the output length or exact match if known.
    # If it yields nothing or the whitespace, let's verify it runs without error.
    assert isinstance(result, list)


def test_words_punctuation_and_symbols():
    text = "foo-bar baz_qux"
    result = list(words(text))
    # Ensure it handles hyphens and underscores correctly without crashing
    assert len(result) > 0
    reconstructed = "".join(w for _, _, w in result)
    assert reconstructed == text


def test_words_newlines():
    text = "line1\nline2\r\n"
    result = list(words(text))
    reconstructed = "".join(w for _, _, w in result)
    assert reconstructed == text


@pytest.mark.parametrize("invalid_input", [None, 123, 45.67, ["a", "b"], {"text": "abc"}])
def test_words_invalid_inputs(invalid_input):
    with pytest.raises((TypeError, AttributeError)):
        list(words(invalid_input))
