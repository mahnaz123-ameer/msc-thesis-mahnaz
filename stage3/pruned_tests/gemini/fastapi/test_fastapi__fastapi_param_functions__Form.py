from fastapi.param_functions import Form
from fastapi.params import Form as ParamFormClass
import pytest


def test_form_default():
    form_param = Form()
    assert isinstance(form_param, ParamFormClass)
    assert form_param.default is ...  # Undefined typically translates to Ellipsis


def test_form_with_explicit_default():
    form_param = Form(default="default_value")
    assert form_param.default == "default_value"


def test_form_with_default_factory():
    form_param = Form(default_factory=list)
    assert form_param.default_factory is list


def test_form_with_media_type():
    form_param = Form(media_type="application/json")
    assert form_param.media_type == "application/json"


def test_form_with_alias():
    form_param = Form(alias="item-alias")
    assert form_param.alias == "item-alias"


def test_form_with_validation_and_serialization_alias():
    form_param = Form(
        validation_alias="val_alias", serialization_alias="ser_alias"
    )
    assert form_param.validation_alias == "val_alias"
    assert form_param.serialization_alias == "ser_alias"


def test_form_with_metadata_constraints():
    form_param = Form(
        gt=0.0,
        ge=1.0,
        lt=10.0,
        le=9.0,
        min_length=2,
        max_length=5,
        pattern=r"^[A-Z]+$",
    )
    assert form_param.gt == 0.0
    assert form_param.ge == 1.0
    assert form_param.lt == 10.0
    assert form_param.le == 9.0
    assert form_param.min_length == 2
    assert form_param.max_length == 5
    assert form_param.pattern == r"^[A-Z]+$"


def test_form_with_deprecated_regex():
    form_param = Form(regex=r"^\d+$")
    assert form_param.regex == r"^\d+$"


def test_form_with_numeric_constraints():
    form_param = Form(
        multiple_of=2.0,
        allow_inf_nan=False,
        max_digits=5,
        decimal_places=2,
    )
    assert form_param.multiple_of == 2.0
    assert form_param.allow_inf_nan is False
    assert form_param.max_digits == 5
    assert form_param.decimal_places == 2


def test_form_with_examples_and_openapi_examples():
    examples = ["example1", "example2"]
    openapi_examples = {"ex1": {"summary": "A test example"}}
    form_param = Form(examples=examples, openapi_examples=openapi_examples)
    assert form_param.examples == examples
    assert form_param.openapi_examples == openapi_examples


def test_form_with_deprecated_example():
    form_param = Form(example="legacy_example")
    assert form_param.example == "legacy_example"


def test_form_with_schema_options():
    form_param = Form(
        title="Test Title",
        description="Test Description",
        include_in_schema=False,
        deprecated=True,
        json_schema_extra={"custom": "value"},
    )
    assert form_param.title == "Test Title"
    assert form_param.description == "Test Description"
    assert form_param.include_in_schema is False
    assert form_param.deprecated is True
    assert form_param.json_schema_extra == {"custom": "value"}


def test_form_edge_case_none_values():
    form_param = Form(
        alias=None,
        title=None,
        description=None,
        gt=None,
        ge=None,
        lt=None,
        le=None,
        min_length=None,
        max_length=None,
        pattern=None,
        regex=None,
        json_schema_extra=None,
    )
    assert form_param.alias is None
    assert form_param.title is None
    assert form_param.description is None
    assert form_param.gt is None
    assert form_param.ge is None
    assert form_param.lt is None
    assert form_param.le is None
    assert form_param.min_length is None
    assert form_param.max_length is None
    assert form_param.pattern is None
    assert form_param.regex is None
    assert form_param.json_schema_extra is None
