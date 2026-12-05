import pytest
from pydantic.alias_generators import to_camel


def test_to_camel_snake_case():
    assert to_camel("snake_case") == "snakeCase"
    assert to_camel("my_var_name") == "myVarName"
    assert to_camel("single") == "single"


def test_to_camel_already_camel_and_leading_underscores():
    assert to_camel("alreadyCamel") == "alreadyCamel"
    assert to_camel("_private_field") == "_privateField"
    assert to_camel("__dunder_field") == "__dunderField"


def test_to_camel_digits_and_empty():
    assert to_camel("v2_field") == "v2Field"
    assert to_camel("") == ""


def test_to_camel_invalid_type():
    with pytest.raises(TypeError):
        to_camel(None)
