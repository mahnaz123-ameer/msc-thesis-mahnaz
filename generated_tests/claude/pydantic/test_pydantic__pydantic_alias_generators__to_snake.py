import pytest

from pydantic.alias_generators import to_snake


def test_camel_case():
    assert to_snake("camelCase") == "camel_case"


def test_pascal_case():
    assert to_snake("PascalCase") == "pascal_case"


def test_kebab_case():
    assert to_snake("kebab-case") == "kebab_case"


def test_already_snake_case():
    assert to_snake("already_snake") == "already_snake"


def test_acronym_followed_by_word():
    assert to_snake("HTTPResponse") == "http_response"


def test_acronym_in_middle():
    assert to_snake("getHTTPResponseCode") == "get_http_response_code"


def test_all_uppercase():
    assert to_snake("ABC") == "abc"


def test_letter_then_digit():
    assert to_snake("version2") == "version_2"


def test_digit_then_uppercase():
    assert to_snake("Version2Beta") == "version_2_beta"


def test_single_lowercase_word():
    assert to_snake("word") == "word"


def test_empty_string():
    assert to_snake("") == ""


def test_mixed_kebab_and_camel():
    assert to_snake("my-camelCase") == "my_camel_case"


@pytest.mark.parametrize("value", [None, 123, b"camelCase"])
def test_non_string_raises_type_error(value):
    with pytest.raises(TypeError):
        to_snake(value)
