import pytest
from pydantic.fields import FieldInfo

from fastapi import params
from fastapi.params import ParamTypes
from fastapi.param_functions import Cookie


def _constraint(field, name):
    for item in getattr(field, "metadata", []):
        if hasattr(item, name):
            return getattr(item, name)
    return None


def test_returns_cookie_param_instance():
    field = Cookie()
    assert isinstance(field, params.Cookie)
    assert isinstance(field, FieldInfo)


def test_default_is_required():
    field = Cookie()
    assert field.is_required()


def test_explicit_default_value():
    field = Cookie("default")
    assert field.default == "default"
    assert not field.is_required()


def test_default_none_makes_optional():
    field = Cookie(None)
    assert field.default is None
    assert not field.is_required()


def test_default_factory():
    field = Cookie(default_factory=list)
    assert field.default_factory is list
    assert not field.is_required()


def test_alias_is_set():
    field = Cookie(alias="x-custom")
    assert field.alias == "x-custom"


def test_title_and_description():
    field = Cookie(title="My title", description="Some description")
    assert field.title == "My title"
    assert field.description == "Some description"


def test_numeric_constraints_recorded():
    field = Cookie(gt=1, ge=2, lt=10, le=9)
    assert _constraint(field, "gt") == 1
    assert _constraint(field, "ge") == 2
    assert _constraint(field, "lt") == 10
    assert _constraint(field, "le") == 9


def test_length_constraints_recorded():
    field = Cookie(min_length=2, max_length=5)
    assert _constraint(field, "min_length") == 2
    assert _constraint(field, "max_length") == 5


def test_pattern_recorded():
    field = Cookie(pattern="^[a-z]+$")
    assert _constraint(field, "pattern") == "^[a-z]+$"


def test_regex_is_deprecated_but_used_as_pattern():
    with pytest.warns(DeprecationWarning):
        field = Cookie(regex="^abc$")
    assert _constraint(field, "pattern") == "^abc$"


def test_example_is_deprecated():
    with pytest.warns(DeprecationWarning):
        Cookie(example="foo")


def test_examples_are_stored():
    field = Cookie(examples=["a", "b"])
    assert field.examples == ["a", "b"]


def test_openapi_examples_are_stored():
    examples = {"normal": {"summary": "Normal", "value": "x"}}
    field = Cookie(openapi_examples=examples)
    assert field.openapi_examples == examples


def test_deprecated_flag():
    field = Cookie(deprecated=True)
    assert field.deprecated is True


def test_include_in_schema_default_true():
    assert Cookie().include_in_schema is True


def test_include_in_schema_false():
    assert Cookie(include_in_schema=False).include_in_schema is False


def test_json_schema_extra():
    field = Cookie(json_schema_extra={"x-extra": 1})
    assert field.json_schema_extra == {"x-extra": 1}


def test_each_call_returns_new_object():
    assert Cookie() is not Cookie()


def test_param_location_is_cookie():
    assert Cookie().in_ == ParamTypes.cookie


def test_default_and_default_factory_together_raises():
    with pytest.raises((TypeError, ValueError)):
        Cookie("default", default_factory=list)


def test_keyword_only_arguments():
    with pytest.raises(TypeError):
        Cookie("default", "alias-as-positional")


def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        Cookie(not_a_real_argument=True)
