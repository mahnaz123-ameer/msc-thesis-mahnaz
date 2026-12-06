import pytest

from pydantic._internal._utils import is_valid_identifier




@pytest.mark.parametrize("name", ["class",      ])
def test_keywords_are_invalid(name):
    assert is_valid_identifier(name) is False










def test_keyword_is_case_sensitive():
    assert is_valid_identifier("Class") is True
    assert is_valid_identifier("none") is True


@pytest.mark.parametrize("value", [None, 123, ["a"]])
def test_non_string_raises_attribute_error(value):
    with pytest.raises(AttributeError):
        is_valid_identifier(value)
