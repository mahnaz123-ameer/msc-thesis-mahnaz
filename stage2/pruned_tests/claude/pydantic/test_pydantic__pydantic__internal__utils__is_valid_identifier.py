import pytest

from pydantic._internal._utils import is_valid_identifier


@pytest.mark.parametrize("name", ["foo", "_private", "camelCase", "x1", "__dunder__", "_"])
def test_valid_identifiers(name):
    assert is_valid_identifier(name) is True


@pytest.mark.parametrize("name", ["class", "def", "None", "True", "False", "import", "lambda"])
def test_keywords_are_invalid(name):
    assert is_valid_identifier(name) is False


@pytest.mark.parametrize("name", ["1abc", "a-b", "has space", "a.b", "$var", "!"])
def test_invalid_characters(name):
    assert is_valid_identifier(name) is False


def test_empty_string_is_invalid():
    assert is_valid_identifier("") is False


def test_unicode_identifier_is_valid():
    assert is_valid_identifier("café") is True


def test_soft_keyword_is_valid():
    assert is_valid_identifier("match") is True


def test_keyword_is_case_sensitive():
    assert is_valid_identifier("Class") is True
    assert is_valid_identifier("none") is True


@pytest.mark.parametrize("value", [None, 123, ["a"]])
def test_non_string_raises_attribute_error(value):
    with pytest.raises(AttributeError):
        is_valid_identifier(value)
