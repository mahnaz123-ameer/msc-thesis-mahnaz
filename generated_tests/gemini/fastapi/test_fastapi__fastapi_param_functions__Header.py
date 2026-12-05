import pytest
from fastapi.param_functions import Header
from fastapi.params import Param


def test_header_default() -> None:
    header_param = Header()
    assert isinstance(header_param, Param)
    assert header_param.default is ...
    assert header_param.convert_underscores is True
    assert header_param.include_in_schema is True


def test_header_with_custom_default() -> None:
    header_param = Header(default="some-default-value")
    assert header_param.default == "some-default-value"


def test_header_with_alias() -> None:
    header_param = Header(alias="X-Custom-Header")
    assert header_param.alias == "X-Custom-Header"


def test_header_convert_underscores() -> None:
    header_param_true = Header(convert_underscores=True)
    assert header_param_true.convert_underscores is True

    header_param_false = Header(convert_underscores=False)
    assert header_param_false.convert_underscores is False


def test_header_string_constraints() -> None:
    header_param = Header(min_length=5, max_length=10, pattern="^[A-Z]+$")
    assert header_param.min_length == 5
    assert header_param.max_length == 10
    assert header_param.pattern == "^[A-Z]+$"


def test_header_numeric_constraints() -> None:
    header_param = Header(ge=1, le=10, gt=0, lt=11, multiple_of=2)
    assert header_param.ge == 1
    assert header_param.le == 10
    assert header_param.gt == 0
    assert header_param.lt == 11
    assert header_param.multiple_of == 2


def test_header_metadata_and_documentation() -> None:
    header_param = Header(
        title="Test Title",
        description="Test Description",
        deprecated=True,
        include_in_schema=False,
    )
    assert header_param.title == "Test Title"
    assert header_param.description == "Test Description"
    assert header_param.deprecated is True
    assert header_param.include_in_schema is False


def test_header_examples() -> None:
    examples_list = ["example1", "example2"]
    openapi_ex = {"example1": {"summary": "A test example"}}
    header_param = Header(
        examples=examples_list,
        openapi_examples=openapi_ex,
    )
    assert header_param.examples == examples_list
    assert header_param.openapi_examples == openapi_ex


def test_header_invalid_arguments_type_handling() -> None:
    # FastAPI/Pydantic param definitions generally accept standard keyword arguments,
    # but passing conflicting or invalid types might raise TypeError or Pydantic errors.
    # Here we verify standard initialization behavior with unexpected types or edge values.
    header_param = Header(min_length="not-an-int")  # type: ignore
    assert header_param.min_length == "not-an-int"
