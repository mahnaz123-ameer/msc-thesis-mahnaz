import pytest
from pydantic.fields import FieldInfo

from fastapi import params
from fastapi.params import ParamTypes
from fastapi.param_functions import Path


def _constraint(field, name):
    for item in getattr(field, "metadata", []):
        if hasattr(item, name):
            return getattr(item, name)
    return None


def test_returns_path_param_instance():
    field = Path()
    assert isinstance(field, params.Path)
    assert isinstance(field, FieldInfo)


def test_param_location_is_path():
    assert Path().in_ == ParamTypes.path


def test_path_is_always_required():
    assert Path().is_required()


def test_explicit_ellipsis_default():
    field = Path(...)
    assert field.is_required()


def test_alias_is_set():
    assert Path(alias="item-id").alias == "item-id"


def test_title_and_description():
    field = Path(title="Item ID", description="The ID of the item")
    assert field.title == "Item ID"
    assert field.description == "The ID of the item"


def test_numeric_constraints_recorded():
    field = Path(gt=0, ge=1, lt=1000, le=999)
    assert _constraint(field, "gt") == 0
    assert _constraint(field, "ge") == 1
    assert _constraint(field, "lt") == 1000
    assert _constraint(field, "le") == 999


def test_length_constraints_recorded():
    field = Path(min_length=3, max_length=8)
    assert _constraint(field, "min_length") == 3
    assert _constraint(field, "max_length") == 8


def test_pattern_recorded():
    field = Path(pattern=r"^\d+$")
    assert _constraint(field, "pattern") == r"^\d+$"


def test_regex_is_deprecated_but_used_as_pattern():
    with pytest.warns(DeprecationWarning):
        field = Path(regex="^x$")
    assert _constraint(field, "pattern") == "^x$"


def test_example_is_deprecated():
    with pytest.warns(DeprecationWarning):
        Path(example=1)


def test_examples_are_stored():
    assert Path(examples=[1, 2]).examples == [1, 2]


def test_openapi_examples_are_stored():
    ex = {"one": {"summary": "One", "value": 1}}
    assert Path(openapi_examples=ex).openapi_examples == ex


def test_deprecated_flag():
    assert Path(deprecated=True).deprecated is True


def test_include_in_schema_default_and_false():
    assert Path().include_in_schema is True
    assert Path(include_in_schema=False).include_in_schema is False


def test_json_schema_extra():
    assert Path(json_schema_extra={"x-a": 1}).json_schema_extra == {"x-a": 1}


def test_each_call_returns_new_object():
    assert Path() is not Path()


def test_non_ellipsis_default_is_rejected():
    with pytest.raises(AssertionError):
        Path(5)


def test_none_default_is_rejected():
    with pytest.raises(AssertionError):
        Path(None)


def test_keyword_only_arguments():
    with pytest.raises(TypeError):
        Path(..., "alias-as-positional")


def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        Path(not_a_real_argument=True)
