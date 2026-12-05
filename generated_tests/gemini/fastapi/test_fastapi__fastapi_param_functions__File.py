from fastapi.param_functions import File
from fastapi.params import File as FastAPIFileParam
import pytest


def test_file_default_creation():
    file_param = File()
    assert isinstance(file_param, FastAPIFileParam)
    assert file_param.media_type == "multipart/form-data"
    assert file_param.include_in_schema is True


def test_file_with_custom_media_type():
    file_param = File(media_type="application/pdf")
    assert isinstance(file_param, FastAPIFileParam)
    assert file_param.media_type == "application/pdf"


def test_file_with_metadata():
    file_param = File(
        title="Upload File",
        description="A test file upload parameter",
        alias="file_alias",
        include_in_schema=True,
    )
    assert isinstance(file_param, FastAPIFileParam)
    assert file_param.title == "Upload File"
    assert file_param.description == "A test file upload parameter"
    assert file_param.alias == "file_alias"
    assert file_param.include_in_schema is True


def test_file_with_string_constraints():
    file_param = File(
        min_length=5,
        max_length=100,
        pattern=r"^test_.*$",
    )
    assert isinstance(file_param, FastAPIFileParam)
    assert file_param.min_length == 5
    assert file_param.max_length == 100
    assert file_param.pattern == r"^test_.*$"


def test_file_with_numeric_constraints():
    file_param = File(
        ge=0.0,
        le=10.0,
        gt=1.0,
        lt=9.0,
    )
    assert isinstance(file_param, FastAPIFileParam)
    assert file_param.ge == 0.0
    assert file_param.le == 10.0
    assert file_param.gt == 1.0
    assert file_param.lt == 9.0


def test_file_with_examples():
    example_list = ["example1.txt", "example2.txt"]
    openapi_ex = {"example1": {"summary": "A sample text file"}}
    file_param = File(
        examples=example_list,
        openapi_examples=openapi_ex,
    )
    assert isinstance(file_param, FastAPIFileParam)
    assert file_param.examples == example_list
    assert file_param.openapi_examples == openapi_ex


def test_file_with_default_and_factory():
    def default_callable():
        return "default.txt"

    file_param = File(default="fallback.txt", default_factory=default_callable)
    assert isinstance(file_param, FastAPIFileParam)
    assert file_param.default == "fallback.txt"
    assert file_param.default_factory == default_callable


def test_file_exclude_from_schema():
    file_param = File(include_in_schema=False)
    assert isinstance(file_param, FastAPIFileParam)
    assert file_param.include_in_schema is False
