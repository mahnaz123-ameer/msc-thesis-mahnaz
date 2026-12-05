import pytest
from fastapi.param_functions import Body
from fastapi.params import Body as FastAPIParamBody


def test_body_default_creation():
    body_param = Body()
    assert isinstance(body_param, FastAPIParamBody)
    assert body_param.media_type == "application/json"
    assert body_param.include_in_schema is True


def test_body_with_custom_values():
    body_param = Body(
        default=10,
        embed=True,
        media_type="application/xml",
        alias="custom_alias",
        title="Custom Title",
        description="Custom Description",
        gt=0,
        ge=1,
        lt=100,
        le=99,
        min_length=2,
        max_length=5,
        pattern="^[a-z]+$",
        strict=True,
        include_in_schema=False,
    )
    assert isinstance(body_param, FastAPIParamBody)
    assert body_param.default == 10
    assert body_param.embed is True
    assert body_param.media_type == "application/xml"
    assert body_param.alias == "custom_alias"
    assert body_param.title == "Custom Title"
    assert body_param.description == "Custom Description"
    assert body_param.gt == 0
    assert body_param.ge == 1
    assert body_param.lt == 100
    assert body_param.le == 99
    assert body_param.min_length == 2
    assert body_param.max_length == 5
    assert body_param.pattern == "^[a-z]+$"
    assert body_param.strict is True
    assert body_param.include_in_schema is False


def test_body_with_default_factory():
    body_param = Body(default_factory=list)
    assert isinstance(body_param, FastAPIParamBody)
    assert body_param.default_factory is list


def test_body_with_examples_and_openapi_examples():
    examples_list = ["example1", "example2"]
    openapi_examples_dict = {
        "ex1": {"summary": "A normal example", "value": "test"}
    }
    body_param = Body(
        examples=examples_list,
        openapi_examples=openapi_examples_dict,
    )
    assert isinstance(body_param, FastAPIParamBody)
    assert body_param.examples == examples_list
    assert body_param.openapi_examples == openapi_examples_dict


def test_body_numeric_constraints():
    body_param = Body(
        multiple_of=2.5,
        allow_inf_nan=False,
        max_digits=5,
        decimal_places=2,
    )
    assert isinstance(body_param, FastAPIParamBody)
    assert body_param.multiple_of == 2.5
    assert body_param.allow_inf_nan is False
    assert body_param.max_digits == 5
    assert body_param.decimal_places == 2


def test_body_deprecated_regex_and_example():
    body_param = Body(
        regex="^[0-9]+$",
        example="legacy_example",
    )
    assert isinstance(body_param, FastAPIParamBody)
    assert body_param.regex == "^[0-9]+$"
    assert body_param.example == "legacy_example"


def test_body_invalid_arguments_type():
    # FastAPI/Pydantic param definitions generally accept various types at construction time
    # and defer strict validation to usage/validation time, but we can verify edge types.
    body_param = Body(
        min_length="not_an_int",  # type: ignore
        max_length=None,
    )
    assert isinstance(body_param, FastAPIParamBody)
    assert body_param.min_length == "not_an_int"
