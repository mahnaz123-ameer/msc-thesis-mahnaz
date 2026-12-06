from fastapi.param_functions import Query
from fastapi.params import Query as QueryParam
import pytest


def test_query_default_values():
    param = Query()
    assert isinstance(param, QueryParam)
    assert param.default is ...


def test_query_with_custom_default():
    param = Query(default="test_default")
    assert param.default == "test_default"


def test_query_with_default_factory():
    def default_func():
        return [1, 2, 3]

    param = Query(default_factory=default_func)
    assert param.default_factory == default_func


def test_query_with_alias_and_metadata():
    param = Query(
        alias="item-query",
        title="Item Query",
        description="A query parameter for items",
        gt=0,
        ge=1,
        lt=100,
        le=99,
        min_length=2,
        max_length=50,
        pattern="^[a-zA-Z]+$",
    )
    assert param.alias == "item-query"
    assert param.title == "Item Query"
    assert param.description == "A query parameter for items"
    assert param.gt == 0
    assert param.ge == 1
    assert param.lt == 100
    assert param.le == 99
    assert param.min_length == 2
    assert param.max_length == 50
    assert param.pattern == "^[a-zA-Z]+$"


def test_query_with_validation_and_serialization_aliases():
    param = Query(
        validation_alias="val_alias",
        serialization_alias="ser_alias",
    )
    assert param.validation_alias == "val_alias"
    assert param.serialization_alias == "ser_alias"


def test_query_numeric_and_advanced_constraints():
    param = Query(
        multiple_of=5.0,
        allow_inf_nan=False,
        max_digits=10,
        decimal_places=2,
        strict=True,
        validate_default=True,
        union_mode="smart",
        fail_fast=True,
    )
    assert param.multiple_of == 5.0
    assert param.allow_inf_nan is False
    assert param.max_digits == 10
    assert param.decimal_places == 2
    assert param.strict is True
    assert param.validate_default is True
    assert param.union_mode == "smart"
    assert param.fail_fast is True


def test_query_examples_and_deprecated():
    param = Query(
        examples=["example1", "example2"],
        example="deprecated_example",
        openapi_examples={"ex1": {"summary": "A test"}},
        deprecated=True,
        include_in_schema=False,
    )
    assert param.examples == ["example1", "example2"]
    assert param.example == "deprecated_example"
    assert param.openapi_examples == {"ex1": {"summary": "A test"}}
    assert param.deprecated is True
    assert param.include_in_schema is False


def test_query_json_schema_extra():
    extra_dict = {"custom_prop": "value"}
    param = Query(json_schema_extra=extra_dict)
    assert param.json_schema_extra == extra_dict


def test_query_edge_case_none_values():
    param = Query(
        default=None,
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
    )
    assert param.default is None
    assert param.alias is None
    assert param.gt is None


def test_query_invalid_types_or_combinations():
    # FastAPI Query accepts various types at runtime and delegates validation to Pydantic,
    # but passing unexpected types should still construct the Query object successfully.
    param = Query(default=123, gt="not-a-number", min_length="invalid")
    assert param.default == 123
    assert param.gt == "not-a-number"
    assert param.min_length == "invalid"
