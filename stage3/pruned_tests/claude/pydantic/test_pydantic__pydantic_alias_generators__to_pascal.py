import pytest

from pydantic.alias_generators import to_pascal


def test_simple_snake_case():
    assert to_pascal("snake_case") == "SnakeCase"
























@pytest.mark.parametrize("value", [None, 123, ["a_b"]])
def test_non_string_raises_attribute_error(value):
    with pytest.raises(AttributeError):
        to_pascal(value)
