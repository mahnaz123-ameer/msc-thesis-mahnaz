import pytest

from pydantic.alias_generators import to_snake












def test_acronym_in_middle():
    assert to_snake("getHTTPResponseCode") == "get_http_response_code"






def test_digit_then_uppercase():
    assert to_snake("Version2Beta") == "version_2_beta"






def test_mixed_kebab_and_camel():
    assert to_snake("my-camelCase") == "my_camel_case"


@pytest.mark.parametrize("value", [None, 123, b"camelCase"])
def test_non_string_raises_type_error(value):
    with pytest.raises(TypeError):
        to_snake(value)
