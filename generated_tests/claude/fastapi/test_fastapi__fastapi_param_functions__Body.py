import pytest
from pydantic.fields import FieldInfo

from fastapi import params
from fastapi.params import ParamTypes
from fastapi.param_functions import Body


def _constraint(field, name):
    for item in getattr(field, "metadata", []):
        if hasattr(item, name):
            return getattr(item, name)
    return None


def test_returns_body_param_instance():
    field = Body()
    assert isinstance(field, params.Body)
    assert isinstance(field, FieldInfo)


def test_default_is_required():
    field = Body()
    assert field.is_required()


def test_explicit_default_value():
    field = Body("default")
    assert field.default == "default"
    assert not field.is_required()


def test_default_none_makes_optional():
    field = Body(None)
    assert field.default is None
    assert not field.is_required()


def test_default_factory():
    field = Body(default_factory=list)
    assert field.default_factory is list
    assert not field.is_required()


def test_alias_is_set():
    field = Body(alias="x-custom")
    assert field.alias == "x-custom"


def test_title_and_description():
    field = Body(title="My title", description="Some description")
    assert field.title == "My title"
    assert field.description == "Some description"


def test_numeric_constraints_recorded():
    field = Body(gt=1, ge=2, lt=10, le=9)
    assert _constraint(field, "gt") == 1
    assert _constraint(field, "ge") == 2
    assert _constraint(field, "lt") == 10
    assert _constraint(field, "le") == 9


def test_length_constraints_recorded():
    field = Body(min_length=2, max_length=5)
    assert _constraint(field, "min_length") == 2
    assert _constraint(field, "max_length") == 5


def test_pattern_recorded():
    field = Body(pattern="^[a-z]+$")
    assert _constraint(field, "pattern") == "^[a-z]+$"


def test_regex_is_deprecated_but_used_as_pattern():
    with pytest.warns(DeprecationWarning):
        field = Body(regex="^abc$")
    assert _constraint(field, "pattern") == "^abc$"


def test_example_is_deprecated():
    with pytest.warns(DeprecationWarning):
        Body(example="foo")


def test_examples_are_stored():
    field = Body(examples=["a", "b"])
    assert field.examples == ["a", "b"]


def test_openapi_examples_are_stored():
    examples = {"normal": {"summary": "Normal", "value": "x"}}
    field = Body(openapi_examples=examples)
    assert field.openapi_examples == examples


def test_deprecated_flag():
    field = Body(deprecated=True)
    assert field.deprecated is True


def test_include_in_schema_default_true():
    assert Body().include_in_schema is True


def test_include_in_schema_false():
    assert Body(include_in_schema=False).include_in_schema is False


def test_json_schema_extra():
    field = Body(json_schema_extra={"x-extra": 1})
    assert field.json_schema_extra == {"x-extra": 1}


def test_each_call_returns_new_object():
    assert Body() is not Body()


def test_default_media_type_is_json():
    assert Body().media_type == "application/json"


def test_custom_media_type():
    assert Body(media_type="application/vnd.api+json").media_type == "application/vnd.api+json"


def test_embed_default_none():
    assert Body().embed is None


def test_embed_true():
    assert Body(embed=True).embed is True


def test_default_and_default_factory_together_raises():
    with pytest.raises((TypeError, ValueError)):
        Body("default", default_factory=list)


def test_keyword_only_arguments():
    with pytest.raises(TypeError):
        Body("default", "alias-as-positional")


def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        Body(not_a_real_argument=True)
