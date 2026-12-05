import asyncio
from typing import List, Optional

import pytest
from pydantic import BaseModel
from fastapi.exceptions import ResponseValidationError
from fastapi.utils import create_model_field
from fastapi.routing import serialize_response


class Item(BaseModel):
    name: str
    price: float = 1.0
    tag: Optional[str] = None


def _field(type_):
    return create_model_field(name="Response", type_=type_, mode="serialization")


def run(**kwargs):
    return asyncio.run(serialize_response(**kwargs))


def test_no_field_uses_jsonable_encoder_dict():
    assert run(response_content={"a": 1}) == {"a": 1}


def test_no_field_with_model():
    result = run(response_content=Item(name="x"))
    assert result == {"name": "x", "price": 1.0, "tag": None}


def test_no_field_none():
    assert run(response_content=None) is None


def test_no_field_list():
    assert run(response_content=[1, "a", None]) == [1, "a", None]


def test_field_with_valid_dict():
    result = run(field=_field(Item), response_content={"name": "x", "price": 2})
    assert result == {"name": "x", "price": 2.0, "tag": None}


def test_field_with_int():
    assert run(field=_field(int), response_content=5) == 5


def test_field_coerces_value():
    assert run(field=_field(int), response_content="5") == 5


def test_field_invalid_raises_response_validation_error():
    with pytest.raises(ResponseValidationError) as exc_info:
        run(field=_field(Item), response_content={"price": 3})
    assert exc_info.value.errors()


def test_field_invalid_type_raises():
    with pytest.raises(ResponseValidationError):
        run(field=_field(int), response_content="not-an-int")


def test_exclude_none():
    result = run(
        field=_field(Item),
        response_content={"name": "x"},
        exclude_none=True,
    )
    assert "tag" not in result


def test_exclude_unset():
    result = run(
        field=_field(Item),
        response_content=Item(name="x"),
        exclude_unset=True,
    )
    assert result == {"name": "x"}


def test_exclude_defaults():
    result = run(
        field=_field(Item),
        response_content={"name": "x", "price": 1.0},
        exclude_defaults=True,
    )
    assert result == {"name": "x"}


def test_include():
    result = run(field=_field(Item), response_content={"name": "x"}, include={"name"})
    assert result == {"name": "x"}


def test_exclude():
    result = run(field=_field(Item), response_content={"name": "x"}, exclude={"price"})
    assert "price" not in result
    assert result["name"] == "x"


def test_not_coroutine_uses_threadpool():
    result = run(field=_field(Item), response_content={"name": "y"}, is_coroutine=False)
    assert result["name"] == "y"


def test_not_coroutine_invalid_raises():
    with pytest.raises(ResponseValidationError):
        run(field=_field(int), response_content="bad", is_coroutine=False)


def test_dump_json_returns_bytes():
    result = run(field=_field(Item), response_content={"name": "x"}, dump_json=True)
    assert isinstance(result, (bytes, bytearray))
    assert b'"name":"x"' in result.replace(b" ", b"")


def test_list_field():
    result = run(field=_field(List[int]), response_content=[1, "2", 3])
    assert result == [1, 2, 3]


def test_requires_keyword_arguments():
    with pytest.raises(TypeError):
        asyncio.run(serialize_response(None, {"a": 1}))


def test_missing_response_content():
    with pytest.raises(TypeError):
        asyncio.run(serialize_response())
