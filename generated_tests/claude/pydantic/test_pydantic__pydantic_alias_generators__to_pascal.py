import pytest

from pydantic.alias_generators import to_pascal


def test_simple_snake_case():
    assert to_pascal("snake_case") == "SnakeCase"


def test_single_word():
    assert to_pascal("hello") == "Hello"


def test_multiple_words():
    assert to_pascal("this_is_a_test") == "ThisIsATest"


def test_single_letters():
    assert to_pascal("a_b_c") == "ABC"


def test_trailing_digit():
    assert to_pascal("snake_2") == "Snake2"


def test_digit_followed_by_letter():
    assert to_pascal("snake_case_2x") == "SnakeCase2X"


def test_mixed_case_input_is_normalised():
    assert to_pascal("HTTP_response") == "HttpResponse"


def test_already_pascal_case():
    assert to_pascal("already_Pascal") == "AlreadyPascal"


def test_empty_string():
    assert to_pascal("") == ""


def test_leading_underscore_is_kept():
    assert to_pascal("_private") == "_Private"


def test_trailing_underscore_is_kept():
    assert to_pascal("trailing_") == "Trailing_"


def test_double_underscore_is_kept():
    assert to_pascal("snake__case") == "Snake__Case"


@pytest.mark.parametrize("value", [None, 123, ["a_b"]])
def test_non_string_raises_attribute_error(value):
    with pytest.raises(AttributeError):
        to_pascal(value)
